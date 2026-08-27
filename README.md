# Simulação de Gravidade - Sistema Solar

Simulação 3D de um sistema solar em Python, com física de gravitação real (Lei da Gravitação de Newton), usando a engine [Ursina](https://www.ursinaengine.org/).

## Funcionalidades

- Simulação dos 8 planetas + Plutão orbitando o Sol, com velocidades e trajetórias calculadas via integração numérica (Euler semi-implícito com substeps para maior estabilidade)
- Simulação da Lua orbitando a Terra
- Anéis visuais para Saturno e Urano, gerados proceduralmente (`make_ring`)
- Câmera livre (`EditorCamera`) para navegar pela cena
- Efeitos visuais simples de brilho (glow) no Sol e em Urano

## Tecnologias

- Python 3
- [Ursina Engine](https://www.ursinaengine.org/) — motor 3D
- [NumPy](https://numpy.org/) — cálculos vetoriais

## Como rodar

1. Clone o repositório:
   ```bash
   git clone https://github.com/angeLoon77/simulacao-gravidade-ursina.git
   cd simulacao-gravidade-ursina
   ```

2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1   # Windows (PowerShell)
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Rode a simulação:
   ```bash
   python space-ursina.py
   ```

## Como funciona a física

Cada planeta tem sua posição e velocidade atualizadas a cada frame com base na força gravitacional exercida pelo Sol (`gravidade()`), usando a fórmula da gravitação universal simplificada:

```
a = G * M / r²
```

A Lua tem uma função própria (`gravidade_lua()`), calculando a força exercida pela Terra sobre ela. As órbitas iniciais são calibradas para que a velocidade tangencial gere uma órbita aproximadamente circular e estável.

## Limitações conhecidas / melhorias futuras

- **Órbita da Lua instável**: em determinados momentos, a Lua apresenta comportamento errático (é "estilingada" ou chega a atravessar a Terra). Isso acontece porque a Lua só sofre a força gravitacional da Terra, sem levar em conta a força do Sol sobre a Terra — com o tempo, esse desalinhamento acumula e, em aproximações muito próximas, a fórmula `1/r³` se torna instável numericamente. Uma versão futura trataria isso como um problema de N-corpos completo, ou adicionaria um fator de amortecimento mais robusto na distância mínima.
- A simulação não tem controle de velocidade/pausa em tempo real.
- Escalas de tamanho, distância e massa dos planetas são arbitrárias, ajustadas para fins visuais e de estabilidade da simulação — não representam proporções reais do sistema solar.

## Sobre o projeto

Este é um projeto pessoal de aprendizado, feito para praticar simulação física, integração numérica e uso de uma engine 3D em Python. A ideia inicial era integrar esta simulação com dados reais de planetas obtidos de uma API (ver projeto [dados-astronomicos](https://github.com/angeLoon77/api-dados-astronomicos)), mas os dois projetos foram mantidos separados por enquanto.
