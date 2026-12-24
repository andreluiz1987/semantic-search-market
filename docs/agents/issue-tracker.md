# Issue tracker: Markdown local

Issues e specs deste repo ficam como arquivos markdown em `.scratch/`. Tudo é escrito em português (pt-BR).

## Convenções

- Uma feature por diretório: `.scratch/<slug-da-feature>/`
- O spec é `.scratch/<slug-da-feature>/spec.md`
- Tickets de implementação: um arquivo por ticket em `.scratch/<slug-da-feature>/issues/<NN>-<slug>.md`, numerados a partir de `01`, nunca um único arquivo com todos
- O estado de triagem fica numa linha `Status:` perto do topo de cada arquivo (strings em `triage-labels.md`)
- Comentários e histórico entram no fim do arquivo, sob o título `## Comentários`

## Quando um skill disser "publique no issue tracker"

Crie um arquivo novo em `.scratch/<slug-da-feature>/` (criando o diretório se preciso).

## Quando um skill disser "busque o ticket relevante"

Leia o arquivo indicado. Normalmente o usuário passa o caminho ou o número.

## Bloqueios

Uma linha `Bloqueado por: NN, NN` perto do topo. Um ticket está liberado quando todos os arquivos listados estão `resolvido`.
