import pandas as pd
import sqlite3
import logging
import requests
from io import BytesIO
from zipfile import ZipFile

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class B3DataPipeline:
    def __init__(self, year: int):
        self.url = f"https://bvmf.bmfbovespa.com.br/InstDados/SerHist/COTAHIST_A{year}.ZIP"
        self.db_name = "b3_market_data.db"
        self.logger = logging.getLogger(__name__)

    def run_pipeline(self):
        try:
            self.logger.info("Iniciando Pipeline Virtualizado...")
            response = requests.get(self.url, timeout=60)
            response.raise_for_status()
            
            with ZipFile(BytesIO(response.content)) as z:
                filename = z.namelist()[0]
                with z.open(filename) as f:
                    specs = [(2, 10), (12, 24), (27, 39), (56, 69), (69, 82), (82, 95), (108, 121), (152, 170)]
                    cols = ['data', 'ticker', 'empresa', 'abertura', 'maximo', 'minimo', 'fechamento', 'volume']
                    
                    reader = pd.read_fwf(f, colspecs=specs, names=cols, skiprows=1, chunksize=15000, encoding='ISO-8859-1')

                    with sqlite3.connect(self.db_name) as conn:
                        is_first = True
                        for chunk in reader:
                            chunk['data_raw'] = chunk['data'] # Backup para limpeza
                            chunk['data'] = pd.to_datetime(chunk['data'], format='%Y%m%d', errors='coerce')
                            chunk = chunk.dropna(subset=['data']) # Remove cabeçalho/rodapé
                            
                            if chunk.empty: continue

                            chunk['ticker'] = chunk['ticker'].str.strip()
                            for col in ['abertura', 'maximo', 'minimo', 'fechamento']:
                                chunk[col] = pd.to_numeric(chunk[col], errors='coerce') / 100
                            
                            chunk[['data', 'ticker', 'empresa', 'abertura', 'maximo', 'minimo', 'fechamento', 'volume']].to_sql(
                                'market_history', conn, if_exists=('replace' if is_first else 'append'), index=False
                            )
                            self.logger.info(f"Lote Processado: {len(chunk)} linhas inseridas. Ativo: {chunk['ticker'].iloc[-1]}")
                            is_first = False

            self.logger.info("PROCESSO CONCLUÍDO COM SUCESSO!")
        except Exception as e:
            self.logger.error(f"Erro: {e}")

if __name__ == "__main__":
    B3DataPipeline(2024).run_pipeline()
