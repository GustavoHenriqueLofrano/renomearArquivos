import os
import re
import unicodedata

def limpar_arquivo(nome_arquivo):   
    nome_normalizado = unicodedata.normalize('NFD', nome_arquivo)
    nome_sem_acentos = ''.join(c for c in nome_normalizado if not unicodedata.combining(c))
    nome_limpo = re.sub(r'[\s\-—–]+', '_', nome_sem_acentos)
    nome_limpo = re.sub(r'[^\w\.]', '', nome_limpo)
    nome_limpo = re.sub(r'_+', '_', nome_limpo)
    nome_limpo = nome_limpo.strip('_')
    return nome_limpo


def renomear_arquivo_na_pasta():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print("Iniciando renomeacao de arquivos:\n")

    arquivos = [f for f in os.listdir() if os.path.isfile(f) and f != os.path.basename(__file__)]

    if not arquivos:
        print("Nenhum arquivo encontrado na pasta (exceto o proprio script)")
        return

    print(f"Encontrados {len(arquivos)} arquivos para processar\n")

    renomeados = 0

    for nome_antigo in arquivos:
        nome_base, extensao = os.path.splitext(nome_antigo)

        novo_nome_base = limpar_arquivo(nome_base)

        if not novo_nome_base:
            print(f"Nao foi possivel gerar um nome valido para '{nome_antigo}'. Mantendo o nome original.")
            continue

        novo_nome = f"{novo_nome_base}{extensao}"

        if novo_nome == nome_antigo:
            print(f"Mantido: '{nome_antigo}' (ja esta no formato correto)")
            continue

        contador = 1
        nome_temp = novo_nome

        while os.path.exists(nome_temp):
            base, ext = os.path.splitext(novo_nome)
            nome_temp = f"{base}_{contador}{ext}"
            contador += 1

        try:
            os.rename(nome_antigo, nome_temp)
            print(f"Renomeado: '{nome_antigo}' -> '{nome_temp}'")
            renomeados += 1
        except OSError as e:
            print(f"Erro ao renomear '{nome_antigo}': {e}")

    print(f"\nProcesso concluido! Foram renomeados {renomeados} arquivos.")
    input("\nPressione Enter para sair...")

if __name__ == "__main__":
    renomear_arquivo_na_pasta()


