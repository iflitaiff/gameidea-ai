# gameidea-ai 🎮

Gerador de conceitos de jogos assistido por IA, desenvolvido na disciplina de Inteligência Artificial do curso de Jogos Digitais — IFRJ.

Utiliza o **Google Gemini API** para criar propostas completas de game design a partir de um gênero informado pelo usuário.

---

## Exemplo de saída

```
Gênero do jogo: roguelike

Título: Void Protocol
Gênero: Roguelike tático com elementos de deck-building
Premissa: Uma IA rogue toma controle de uma estação espacial...
Mecânica central: Escolha de módulos de hack que formam combos...
Loop de jogo: Curto — explorar salas e coletar fragmentos...
Diferencial: Os inimigos dropam código que o jogador combina...
Inspirações: Hades, Slay the Spire, Duskers
```

---

## Pré-requisitos

- Windows 10 (build 19041+) ou Windows 11 com WSL2
- Ubuntu no WSL2
- Python 3.10+
- Conta Google com acesso ao [Google AI Studio](https://aistudio.google.com)

---

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/iflitaiff/gameidea-ai.git
cd gameidea-ai
```

### 2. Crie e ative o ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a API Key

Obtenha sua chave em [aistudio.google.com](https://aistudio.google.com) → **Get API key**.

```bash
echo 'export GEMINI_API_KEY="SUA_CHAVE_AQUI"' >> ~/.bashrc
source ~/.bashrc
```

> ⚠️ Nunca coloque a chave diretamente no código nem suba para o GitHub.

---

## Uso

```bash
python3 gameidea.py
```

O script solicitará um gênero e gerará um conceito completo. Ao final, oferece a opção de salvar o resultado em um arquivo `.txt`.

---

## Estrutura do projeto

```
gameidea-ai/
├── gameidea.py       # Script principal
├── requirements.txt  # Dependências Python
├── .gitignore        # Arquivos ignorados pelo Git
└── README.md         # Este arquivo
```

---

## Ideias para expandir

- Adicionar modo interativo (chat) para refinar ideias em múltiplos turnos
- Gerar fichas de NPCs com personalidade e diálogos
- Criar lore e worldbuilding completos para o universo do jogo
- Exportar para formato GDD (Game Design Document)
- Integrar com Unity ou Godot via HTTP

---

## Referências

- [Google Gemini API — Documentação](https://ai.google.dev/gemini-api/docs)
- [Google AI Studio](https://aistudio.google.com)
- [WSL2 — Microsoft Docs](https://learn.microsoft.com/pt-br/windows/wsl/)

---

## Licença

Uso educacional — IFRJ · Jogos Digitais · Disciplina de Inteligência Artificial.
