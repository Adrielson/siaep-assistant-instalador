# Narração dos vídeos tutoriais

Arquivos para gerar a voz dos vídeos do SIAEP Turbo no seu computador (precisa de Python 3 e de internet).
Os textos são só as falas dos vídeos; não há dados de alunos.

## Passos (Windows: Prompt de Comando ou PowerShell, dentro desta pasta `narracao`)

```
pip install edge-tts
python gerar_voz.py --amostras
python gerar_voz.py 02/falas.json --voz pt-BR-AntonioNeural
```

Cada vídeo tem a sua pasta (`01`, `02`, …). Voz usada na série: **pt-BR-ThalitaNeural**, por exemplo:
`python gerar_voz.py 01/falas.json --voz pt-BR-ThalitaNeural`

Se o Windows bloquear o `pip`, use `python -m pip install edge-tts`.

1. Instala o gerador de voz.
2. Cria `amostra-pt-BR-AntonioNeural.mp3`, `amostra-pt-BR-FranciscaNeural.mp3` e `amostra-pt-BR-ThalitaNeural.mp3`. Ouça e escolha.
3. Gera `02/audio/001.mp3` … `019.mp3` com a voz escolhida (troque o nome depois de `--voz`).
   Opcional: `--velocidade +5%` (mais rápido) ou `--velocidade -5%` (mais devagar).

Depois, compacte a pasta `02/audio` e envie para o Claude montar o vídeo final.

Se `python` não for reconhecido, tente `py` no lugar (ex.: `py gerar_voz.py --amostras`).

Para refazer só algumas falas (ex.: a fala 8 do vídeo 07): `python gerar_voz.py 07/falas.json --voz pt-BR-ThalitaNeural --so 8` (várias: `--so 3,8`).
