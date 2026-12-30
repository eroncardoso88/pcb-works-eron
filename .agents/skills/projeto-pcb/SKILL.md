---
name: projeto-pcb
description: >-
  Guia passo a passo para aprender e executar projetos de PCB do zero (esquemático,
  seleção de componentes/footprints, layout, regras de design, DRC e geração de Gerbers
  para fabricação), adaptado ao nível do usuário (experiência executando projetos prontos,
  iniciando autoria própria).
---

# Skill: Projeto de PCB do Zero

Use esta *skill* quando o usuário quiser projetar uma placa de circuito impresso (PCB) do zero, adaptar um circuito ou preparar arquivos para fabricação (JLCPCB, PCBWay, etc.).

## 1. Princípio Pedagógico

O usuário já executou muitos projetos do GitHub/Google, então conhece a parte prática de montagem e soldagem, mas está **começando a projetar por conta própria**.
- Explique sempre o **porquê** das decisões de engenharia (sem jargão vazio).
- Valide se os componentes escolhidos são fáceis de soldar com a bancada atual (**Quicko T12-942** + **YiHUA 8858 IV** + **MICROLONG 1080P**). Ex: preferir encapsulamentos `0603`/`0805` e `SOIC`/`TSSOP` em vez de `0201`/`BGA` quando não for obrigatório.

## 2. Ferramenta Principal Recomendada

- **KiCad** (roda nativamente no **Linux**, **Windows** e **Mac** da bancada, gratuito, sem limite de camadas/tamanho e padrão da indústria open-source) ou **EasyEDA** (integração direta com catálogo LCSC/JLCPCB).
- Sempre que iniciar um projeto, crie uma subpasta em `projetos-pcb/<nome-do-projeto>/`.

## 3. Fluxo de Trabalho em 6 Fases

1. **Especificação:**
   - Função da placa, tensões de entrada/saída, corrente máxima por linha, interfaces (USB-C, Mini USB, JST, headers) e restrições mecânicas (tamanho, furos de fixação).
2. **Esquemático (Schematic Capture):**
   - Dividir em blocos funcionais (Alimentação/Proteção, Controle/MCU, Interfaces/Conectores).
   - Incluir boas práticas obrigatórias: capacitores de desacoplamento (`100nF`) perto de cada pino VCC de CI, proteção contra inversão/ESD quando aplicável, pontos de teste (`TP`) para facilitar medições com multímetro/ponta de prova.
   - Rodar **ERC (Electrical Rules Check)** antes de ir para o layout.
3. **Seleção de Footprints & Componentes:**
   - Verificar disponibilidade real (LCSC/JLCPCB ou estoque local do usuário em `docs/lista-de-compras-estoque.md`).
   - Conferir pinagem no datasheet antes de fechar o footprint (especialmente conectores USB e reguladores).
4. **Layout da PCB:**
   - Posicionamento lógico (conectores na borda, capacitores de desacoplamento colados nos pinos, cristais curtos).
   - Largura de trilha calculada para a corrente (ex: sinais `0.2mm–0.25mm`, alimentação `0.5mm–1.5mm+` dependendo da corrente e cobre 1oz).
   - Plano de terra (`GND pour`) contínuo para retorno limpo e dissipação térmica.
   - Silkscreen claro (valores, polaridade de diodos/capacitores/conectores, versão e nome da placa).
5. **Verificação (DRC):**
   - Rodar **DRC (Design Rule Check)** com as regras do fabricante (ex: JLCPCB 2 camadas: trilha/espaçamento mínimo 0.127mm / 5 mil, via mínima 0.3mm furo / 0.45mm anel).
6. **Saída para Fabricação:**
   - Gerar arquivos **Gerber + Drill (Excellon)**, **BOM** e **CPL (Pick & Place)** se for usar montagem SMD (PCBA).
   - Se o usuário quiser testar/prototipar com ferramentas de bancada antes de mandar fabricar, avaliar viabilidade.

## 4. Regra de Sugestão de Compra

Se o projeto envolver sinais de alta velocidade, fontes chaveadas (buck/boost) ou debug de firmware onde um analisador lógico ou osciloscópio faria diferença na validação da placa montada, aplique a regra de sugestão de compra proativa com busca na web.
