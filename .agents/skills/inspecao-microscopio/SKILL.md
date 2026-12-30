---
name: inspecao-microscopio
description: >-
  Fluxo de inspeção visual de placas usando imagens capturadas pelo mini microscópio
  MICROLONG 1080P (via USB ou SD Card) e pela câmera térmica NOYAFA (smartphone).
---

# Skill: Inspeção Visual (Microscópio & Câmera Térmica)

Use esta *skill* sempre que o usuário enviar ou salvar imagens do **MICROLONG 1080P** ou da câmera térmica **NOYAFA** para análise.

## 1. Como Receber e Ler as Imagens

- Peça ao usuário para salvar a imagem na pasta do caso (ex: `reparos/<caso>/`) ou enviar diretamente no chat.
- Se estiver em arquivo local, use `read_file` com `ImageOptions` (`MediaResolution: "high"`) para inspecionar os mínimos detalhes de pads, trilhas e marcações de CIs.

## 2. Checklist de Inspeção no Microscópio (MICROLONG 1080P)

Ao analisar uma foto de placa, examine sistematicamente:
1. **Oxidação e Líquidos:** Resíduos esverdeados/brancos ao redor de capacitores, resistores, conectores FPC ou debaixo de CIs/blindagens.
2. **Componentes Danificados:** Capacitores MLCC rachados/escurecidos, resistores abertos/queimados, CIs com bolha, furo ou trinca no encapsulamento.
3. **Solda e Conectores:**
   - Solda fria (opaca/granulada) ou trincada em pinos de conectores USB/FPC/HDMI/PCIe.
   - Pontes de solda (curto entre pinos adjacentes).
   - Pads arrancados (identificar se o pad ia para uma camada interna, era `NC` ou seguia por uma trilha visível na superfície).
4. **Trilhas e Vias:** Trilhas rompidas por impacto/parafuso errado (muito comum em furos de parafuso de iPhone/notebook) ou corrosão em vias.

## 3. Checklist de Inspeção Térmica (NOYAFA)

Ao analisar uma imagem térmica:
1. Identifique o ponto mais quente (atenção a reflexos metálicos em blindagens/conectores — metal reflete calor e pode enganar!).
2. Peça ao usuário para aplicar **álcool isopropílico** ou **breu (rosin)** na área apontada pela NOYAFA enquanto injeta tensão baixa com a **Joyfox (30V/10A)** para confirmar qual componente exato está evaporando/derretendo primeiro.

## 4. Saída Esperada

- Descreva exatamente **o que está visível** na imagem (sem inventar marcações ilegíveis — se estiver borrado ou com reflexo de fluxo, peça uma nova foto após limpeza com isopropílico ou com ângulo de luz diferente).
- Indique o próximo passo prático (ex: raspar trilha com bisturi, fazer jumper com fio 0.01mm e selar com máscara UV, ou medir resistência/diodo no ponto X).
