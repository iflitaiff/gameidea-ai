import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

PROMPT_TEMPLATE = """
Você é um game designer experiente com conhecimento amplo de mecânicas, narrativas e tendências da indústria.

Gere um conceito completo de jogo para o gênero: {genero}

Responda EXATAMENTE neste formato:

Título: <nome original e criativo>
Gênero: <gênero detalhado com subgênero se aplicável>
Premissa: <2-3 frases descrevendo o universo e o conflito central>
Mecânica central: <a mecânica principal que define a jogabilidade>
Loop de jogo: <o ciclo básico de ações do jogador (curto, médio e longo prazo)>
Diferencial: <o que torna este jogo único em relação a outros do mesmo gênero>
Inspirações: <2-3 jogos existentes que influenciariam este design>
"""

def gerar_conceito(genero: str) -> str:
    prompt = PROMPT_TEMPLATE.format(genero=genero)
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )
    return response.text

def main():
    print("=" * 52)
    print("  gameidea-ai — Gerador de Conceitos com Gemini")
    print("=" * 52)
    print()

    genero = input("Gênero do jogo (ex: roguelike, RPG, puzzle): ").strip()

    if not genero:
        print("Nenhum gênero informado. Usando 'aventura' como padrão.")
        genero = "aventura"

    print()
    print("Gerando conceito...")
    print()

    conceito = gerar_conceito(genero)

    print("─" * 52)
    print(conceito)
    print("─" * 52)

    salvar = input("\nSalvar em arquivo? (s/n): ").strip().lower()
    if salvar == "s":
        nome_arquivo = f"conceito_{genero.replace(' ', '_')}.txt"
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            f.write(f"Gênero solicitado: {genero}\n\n")
            f.write(conceito)
        print(f"Salvo em: {nome_arquivo}")

if __name__ == "__main__":
    main()
