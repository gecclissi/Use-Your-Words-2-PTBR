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
| Sub the Title | pronto | pronto |
| Survey Says | pronto | pronto |
| Out of the Question | pronto | pronto |
| Sign Me Up | pronto | pronto |
| Extra Extra, Book It | só imagem | pronto |
| Letterheads | só imagem | pronto (recriadas para bater com as iniciais) |

Vídeos, imagens e locução continuam em inglês, assim como
a página do celular (www.party.codes), que não faz parte dos arquivos do jogo.

## Como funciona

O jogo 1 usava o XUnity.AutoTranslator. O 2 é compilado em IL2CPP e lê os textos
de CSVs abertos, então basta trocar esses arquivos, sem nenhuma DLL.

- `traducoes/<Modo>.txt` (perguntas) e `<Modo>.respostas*.txt` (Respostas da Casa),
  no formato `#Id [coluna]texto`. Edite aqui. Em Letterheads, cada palavra precisa
  começar com a inicial que aparece na imagem.
- `ferramentas/gerar.py`: valida e gera os CSVs; com `--instalar`, copia para o jogo.
  Se o jogo não estiver em `E:\steam`, defina a variável `UYW2_DIR`.

`^^` no começo de um texto, `{0}`, `[NUMBER]`, `%ANSWER%` e as tags `<...>` são
lidos pelo jogo e precisam ser mantidos. O script acusa erro se algum sumir.

Se o jogo atualizar, restaure os arquivos pela Steam e apague a pasta
`originais/` antes de gerar de novo.
