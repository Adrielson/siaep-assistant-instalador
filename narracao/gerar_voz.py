"""Gera a narração dos vídeos do SIAEP Turbo com voz neural em português (Microsoft Edge TTS, gratuito).

Rode no SEU computador (precisa de internet):
    pip install edge-tts
    python gerar_voz.py falas.json                 → pasta "audio" ao lado do falas.json, um .mp3 por cena
    python gerar_voz.py falas.json --voz pt-BR-FranciscaNeural --velocidade +5%
    python gerar_voz.py falas.json --so 8          → refaz só a fala 8 (ou --so 3,8 para várias)
    python gerar_voz.py --amostras                 → amostra.mp3 de cada voz, para escolher

Vozes pt-BR comuns: pt-BR-AntonioNeural (masculina), pt-BR-FranciscaNeural (feminina), pt-BR-ThalitaNeural (feminina).
Depois, envie a pasta "audio" (ou o .zip dela) para o Claude montar o vídeo final.
"""
import argparse, asyncio, json, sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    sys.exit("Instale antes:  pip install edge-tts")

VOZES = ["pt-BR-AntonioNeural", "pt-BR-FranciscaNeural", "pt-BR-ThalitaNeural"]
AMOSTRA = "Olá! Neste vídeo, você vai aprender a lançar os conteúdos das suas aulas no SIAEP com o SIAEP Turbo."

# Pronúncia: a voz lê melhor estas palavras assim (só no áudio; a legenda fica com a grafia normal).
PRONUNCIA = {
    "SIAEP": "Siaépe",
    "LGPD": "L G P D",
    "COBIT": "Cóbit",
    "ITIL": "Ítil",
    "dry-run": "drai-ran",
}


def falar(texto: str) -> str:
    for a, b in PRONUNCIA.items():
        texto = texto.replace(a, b)
    return texto


async def gerar(texto, voz, velocidade, destino: Path):
    await edge_tts.Communicate(falar(texto), voz, rate=velocidade).save(str(destino))


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("falas", nargs="?")
    ap.add_argument("--voz", default="pt-BR-AntonioNeural")
    ap.add_argument("--velocidade", default="+0%", help="ex.: +5%% ou -5%%")
    ap.add_argument("--amostras", action="store_true")
    ap.add_argument("--so", default="", help="números das falas a refazer, ex.: 8 ou 3,8")
    a = ap.parse_args()
    if a.amostras:
        for v in VOZES:
            await gerar(AMOSTRA, v, a.velocidade, Path(f"amostra-{v}.mp3"))
            print("amostra:", f"amostra-{v}.mp3")
        return
    if not a.falas:
        ap.error("informe o falas.json")
    arq = Path(a.falas)
    dados = json.loads(arq.read_text(encoding="utf-8"))
    pasta = arq.parent / "audio"
    pasta.mkdir(exist_ok=True)
    so = {int(x) for x in a.so.replace(" ", "").split(",") if x}
    if not so:
        (pasta / "voz.txt").write_text(f"{a.voz} {a.velocidade}\n", encoding="utf-8")
    for f in dados["falas"]:
        if so and f["n"] not in so:
            continue
        destino = pasta / f"{f['n']:03d}.mp3"
        await gerar(f["texto"], a.voz, a.velocidade, destino)
        print(f"{destino.name}  {f['texto'][:70]}")
    print(f"\nPronto: {len(so) if so else len(dados['falas'])} arquivo(s) em {pasta}")


asyncio.run(main())
