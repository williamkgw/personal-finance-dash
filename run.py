from pathlib import Path
import pandas as pd

import sqlite3

if __name__ == "__main__":
    base_dir = Path("warehouse/filespace/inbound")
    inbound_file = base_dir.joinpath("incoming_document.csv")
    outgoing_file = base_dir.joinpath("outgoing_document.csv")

    df_incoming = pd.read_csv(inbound_file, sep=";") \
                    .rename(columns={
                        "Descrição": "DESC",
                        "Valor": "VAL",
                        "Data": "DATA",
                        "Quantidade de Parcelas": "QNT_PARC",
                        "Número da Parcela": "NUM_PARC",
                        "Descrição Complementar": "DESC_COMPL",
                        "Categoria": "CAT",
                        "Sub-Categoria": "SUB_CAT",
                        "Origem": "ORGM",
                        "Instituição": "INST",
                        "Agência": "AGNC",
                        "Conta": "CONT"
                    })
    df_incoming["DATA"] = pd.to_datetime(df_incoming["DATA"], dayfirst=True)

    df_outgoing = pd.read_csv(outgoing_file, sep=";") \
                    .rename(columns={
                        "Descrição": "DESC",
                        "Valor": "VAL",
                        "Data": "DATA",
                        "Quantidade de Parcelas": "QNT_PARC",
                        "Número da Parcela": "NUM_PARC",
                        "Descrição Complementar": "DESC_COMPL",
                        "Categoria": "CAT",
                        "Sub-Categoria": "SUB_CAT",
                        "Origem": "ORGM",
                        "Instituição": "INST",
                        "Agência": "AGNC",
                        "Conta": "CONT"
                    })
    df_outgoing["DATA"] = pd.to_datetime(df_outgoing["DATA"], dayfirst=True)

    db_file = Path("warehouse/tablespace/controle_financeiro.db")
    conn = sqlite3.connect(db_file)

    df_incoming.to_sql(name="incoming", con=conn, index=False)
    df_outgoing.to_sql(name="outgoing", con=conn, index=False)

