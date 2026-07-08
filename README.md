# Organizador de Downloads (Python)

Este projeto é um script em Python que desenvolvi para resolver um problema comum: a bagunça na pasta de downloads. Ele roda em segundo plano e move automaticamente os arquivos baixados para pastas organizadas por tipo (.pdf para Documentos, .png para Imagens, etc.).

## O que o script faz
- Organiza arquivos automaticamente por extensão.
- Ignora pastas para evitar mover o que já está organizado.
- Ignora arquivos temporários do Word (aqueles que começam com `~$`) e arquivos ocultos do sistema.

## Como usar
Para rodar o script manualmente, basta ter o Python instalado e executar o comando abaixo no terminal dentro da pasta do arquivo:

```bash
python organizador.py
```

## Automação no Windows (Segundo plano)
Para que o script funcione sozinho sem precisar abrir o terminal toda vez, configurei o Agendador de Tarefas do Windows para chamar o executável `pythonw` diariamente, passando o caminho do script como argumento. Isso faz com que a pasta seja limpa em segundo plano de forma silenciosa.

## Tecnologias
- Python 3 (utilizando apenas os módulos nativos os e shutil, sem necessidade de instalar dependências externas).
