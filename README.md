# Um script Python simples para limpar e padronizar nomes de arquivos em um diretório.

## Funcionalidades
- Remove acentos e caracteres especiais
- Substitui espaços e hífens e travessões por underscores
- Remove caracteres não alfanuméricos
- Mantém a extensão original do arquivo
- Evita sobrescrita de arquivos existentes
- Interface simples no terminal

## Como Usar
1. Coloque o script 'app.py' na pasta que contém os arquivos que deseja renomear
2. Execute o script:
   python app.py
3. O script irá:
   - Listar todos os arquivos na pasta 
   - Mostrar o novo nome de cada arquivo
   - Renomear os arquivos automaticamente
   - Exibir um resumo das alterações

## Requisitos
- Python 

## Exemplo
Antes:
meu arquivo com acentuação - teste.pdf
arquivo com espaço  e   múltiplos   espaços.txt
arquivo!@#com$%^caracteres&*()especiais.jpg

Depois:
meu_arquivo_com_acentuacao_teste.pdf
arquivo_com_espaco_e_multiplos_espacos.txt
arquivocomcaracteresespeciais.jpg

## Notas
- O script não renomeia pastas, apenas arquivos
- O script não renomeia a si mesmo (caso não tenha apenas ele na pasta)
- Nomes de arquivo vazios ou inválidos serão mantidos
- O script pergunta confirmação antes de sair (pressionar enter)
