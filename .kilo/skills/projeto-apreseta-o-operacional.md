name: projeto-apreseta-o-operacional
description: Skill do projeto "apreseta-o-operacional". Garante que qualquer arquivo .py solto na raiz do projeto seja movido para a pasta scripts/ e que a organização de pastas siga o padrão do projeto (apresentações em pastas próprias, assets em cada apresentação, docs/base para documentos de suporte, scripts para arquivos Python de teste).

instructions:
- Quando um arquivo .py estiver solto na raiz do projeto, mova-o para a pasta scripts/.
- Nunca deixe arquivos .py soltos na raiz do projeto.
- A pasta scripts/ é o destino exclusivo para arquivos Python de teste e utilitários.
- As pastas de apresentação seguem o padrão: "Setor Operacional - <Nome> - AAAA-MM-DD".
- Documentos de suporte (PDFs, DOCX) ficam em docs/base/.
- Não modifique o conteúdo dos arquivos .py, apenas mova-os para scripts/.

files:
- scripts/
- docs/base/
