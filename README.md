# Pipeline de Extração e Processamento de Dados Históricos - B3

## Visão Geral
Este projeto consiste em um pipeline de dados desenvolvido em Python para a automação do processo de coleta e estruturação das séries históricas da B3 (Série COTAHIST). O sistema realiza o download dos arquivos brutos em formato posicional, executa a sanitização dos dados e faz a persistência em um banco de dados relacional para análises posteriores.

## Desafios Técnicos e Soluções
Durante o desenvolvimento, o principal desafio foi o processamento de grandes volumes de dados em ambiente de hardware limitado. A solução foi estruturada em três pilares:

* **Eficiência de Memória:** Implementação de processamento por lotes (chunks) e leitura via streaming diretamente do arquivo comprimido. Isso eliminou falhas de execução por estouro de memória (OOM) e permitiu a escalabilidade do script.
* **Integridade dos Dados:** Desenvolvimento de lógica de limpeza para remoção de cabeçalhos e rodapés específicos do layout da B3, além da conversão precisa de tipos primitivos para objetos de data e valores monetários corrigidos.
* **Persistência Relacional:** Estruturação dos dados em SQLite, facilitando consultas complexas de volume e volatilidade que seriam inviáveis em arquivos de texto puro.

## Estrutura do Projeto
* main.py: Script principal contendo a lógica de ETL (Extract, Transform, Load).
* requirements.txt: Documentação das dependências do projeto para reprodutibilidade.
* .gitignore: Protocolo de segurança para evitar a subida de ambientes virtuais e bancos de dados locais para o repositório.

## Instruções de Execução
O projeto foi desenvolvido em ambiente Linux (Mint/Ubuntu) utilizando Python 3.12.

1. Instalação das dependências:
   pip install -r requirements.txt

2. Execução do pipeline:
   python3 main.py

## Competências Demonstradas
* Engenharia de Dados e ETL.
* Manipulação de bibliotecas de análise de dados (Pandas).
* Gestão de bancos de dados SQL.
* Otimização de performance e gestão de recursos de hardware.
