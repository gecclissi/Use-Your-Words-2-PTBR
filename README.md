# Use-Your-Words-2-PTBR

Tradução para PT-BR de Use Your Words 2. Continuação do projeto
[Use-Your-Words-PTBR](https://github.com/gecclissi/Use-Your-Words-PTBR).

## Instalar

Copie a pasta `UseYourWords2_Data`, de dentro de `Traducao_UYW2_PTBR`, para a
pasta do jogo (onde fica o `UseYourWords2.exe`) e aceite substituir os arquivos.
Deixe o jogo no primeiro idioma da lista: o português ocupa o lugar do inglês.
Para desfazer, use "Verificar integridade dos arquivos" na Steam.

## Situação

| Parte | Perguntas | Respostas da Casa |
|---|---|---|
| Interface e menus | pronto | não tem |
| Atividades dos espectadores | pronto | não tem |
| Blank-O-Matic | pronto | pronto |
| Sub the Title | pronto | falta |
| Survey Says | pronto | falta |
| Out of the Question | pronto | falta |
| Sign Me Up | pronto | falta |
| Extra Extra, Book It | só imagem | falta |
| Letterheads | só imagem | falta (precisa respeitar as iniciais) |

O que falta aparece em inglês. Vídeos, imagens e locução também continuam em inglês.

## Como funciona

O jogo 1 usava o XUnity.AutoTranslator. O 2 é compilado em IL2CPP e lê os textos
de CSVs abertos, então basta trocar esses arquivos, sem nenhuma DLL.

- `traducoes/*.txt`: a tradução, no formato `#Id [coluna]texto`. Edite aqui.
- `ferramentas/gerar.py`: valida e gera os CSVs; com `--instalar`, copia para o jogo.
  Se o jogo não estiver em `E:\steam`, defina a variável `UYW2_DIR`.

`^^` no começo de um texto, `{0}`, `[NUMBER]`, `%ANSWER%` e as tags `<...>` são
lidos pelo jogo e precisam ser mantidos. O script acusa erro se algum sumir.

Se o jogo atualizar, restaure os arquivos pela Steam e apague a pasta
`originais/` antes de gerar de novo.
