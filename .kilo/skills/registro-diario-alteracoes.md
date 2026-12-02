name: registro-diario-alteracoes
description: Skill que obriga a criação de um registro diário de alterações sempre que houver mudanças no projeto. Cada dia gera um arquivo .md na pasta de registros, nomeado com a data do registro (AAAA-MM-DD.md).

instructions:
- Toda vez que uma alteração for feita em qualquer arquivo do projeto, crie ou atualize o arquivo de registro do dia atual.
- Os registros ficam na pasta .kilo/registros/ (ou registros/ na raiz, conforme convenção do projeto).
- O nome do arquivo deve seguir o padrão: AAAA-MM-DD.md (exemplo: 2026-12-02.md).
- Um registro por dia: se o arquivo do dia já existir, acrescente a nova alteração ao final dele; se não existir, crie-o.
- Cada entrada de registro deve incluir: data/hora da alteração, arquivos afetados e breve descrição do que foi feito.
- Quando o dia mudar (nova data), crie automaticamente um novo arquivo de registro para aquele dia.
- Não apague registros de dias anteriores.

exemplo de entrada:
## 2026-12-02 22:35 - Alteração no slider de treinamento
- Arquivos: Setor Operacional - Treinamento - 2026-12-02/index.html
- Descrição: Ajustado para conter apenas 5 slides (capa + 3 capas de módulo + considerações finais).

files:
- .kilo/registros/
