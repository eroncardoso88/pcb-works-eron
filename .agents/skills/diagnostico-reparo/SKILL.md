---
name: diagnostico-reparo
description: >-
  Fluxo de diagnóstico e reparo de placas (PCs, Notebooks, Macs, Placas de Vídeo e Celulares)
  adaptado exatamente ao inventário da bancada do usuário (Joyfox 30V/10A, NOYAFA térmica,
  MICROLONG 1080P, Quicko T12-942, YiHUA 8858 IV, multímetro padrão e ambiente Linux/Windows/Mac).
---

# Skill: Diagnóstico e Reparo de Placas

Use esta *skill* sempre que o usuário trouxer um equipamento com defeito para diagnosticar ou reparar (PC/Notebook, MacBook/iMac, GPU ou Celular).

## 1. Preparação e Registro do Caso

1. Crie ou use uma subpasta em `reparos/<marca-modelo-defeito>/` para salvar notas, esquemas/boardviews gratuitos baixados sob demanda e fotos do microscópio/térmica.
2. Consulte `docs/inventario-bancada.md` para garantir que **nenhum passo** dependa de ferramentas pendentes (como osciloscópio, pré-aquecedor ou gravador de BIOS) sem antes avisar o usuário.
3. Consulte `youtube-kb/INDEX.md`: se algum canal/vídeo tiver uma técnica ou padrão de falha aplicável ao caso, **cite nominalmente** o vídeo, o timestamp exato (`?t=`) e o motivo pelo qual aquela referência ajuda no reparo.

## 2. Sequência Padrão de Diagnóstico (Sem Energizar Primeiro!)

1. **Triagem e Histórico:** Pergunte sintoma exato, histórico (queda, líquido, pico de energia, tentativa anterior de reparo) e modelo exato da placa (`820-xxxx` em Macs, part number da GPU/notebook/celular).
2. **Inspeção Visual (MICROLONG 1080P):**
   - Peça fotos via USB/SD Card se houver suspeita de oxidação, componente rachado/estourado, trilha rompida ou solda fria.
   - Ative a *skill* `inspecao-microscopio` se o usuário enviar imagens.
3. **Medição a Frio (Multímetro em Resistência / Modo Diodo):**
   - **Antes de plugar a fonte:** meça resistência para o terra nas principais linhas de alimentação (entrada DC/USB-C, `PPBUS_G3H` em Mac, `12V`/`PEX`/`NVVDD`/`FBVDDQ` em GPU, `VBAT`/`VCC_MAIN` em celular).
   - Compare com valores esperados (lembrando que VCore de CPU/GPU tem resistência naturalmente muito baixa, na casa de ohms ou sub-ohm — nunca assuma curto em VCore sem checar com a topologia).

## 3. Energização Segura e Localização de Curto

1. **Fonte de Bancada Joyfox (30V / 10A):**
   - **Para alimentação normal:** configure tensão nominal da placa e limite de corrente seguro antes de ligar. Observe o consumo em mA/A para identificar em qual estágio do *power sequence* a placa para.
   - **Para injeção de tensão em linha em curto:**
     - **NUNCA** injete tensão maior que a nominal da linha (ex: linha de 1V/1.8V → comece com `0.8V–1.0V`; linha de 3.3V → `1.0V–2.5V`; `PPBUS_G3H` / `VBAT` → `1.0V–4.0V`).
     - Comece com limite de corrente baixo (`1A–2A`) e suba gradualmente apenas se necessário, monitorando com a **câmera térmica NOYAFA** no celular.
     - **Atenção crítica:** Se o curto estiver na linha de VCore/GPU/CPU, não injete tensão sem isolar ou confirmar que o MOSFET de alta não está em curto para a linha principal (risco de queimar o silício).

## 4. Retrabalho Térmico (Limites da Bancada)

- **Quicko T12-942 (1 ponta T12):** Excelente para SMD pequeno/médio, conectores e jumpers. Para planos de terra grandes (GPUs, placas-mãe de PC/Mac), use fluxo (`NC-559-ASM` ou `RMA-233`) e ajude com pré-aquecimento local usando a **YiHUA 8858 IV** em temperatura moderada.
- **YiHUA 8858 IV (ar quente no punho):**
  - Proteja conectores plásticos e blindagens vizinhas com fita/proteção térmica.
  - Em **placas grossas multicamadas (GPUs, Macs, placa-mãe desktop)** ou **BGA grande (VRAM/GPU/PMIC)**, o soprador portátil sem pré-aquecedor perde calor rapidamente para o plano de terra. Alerte o usuário sobre o risco de delaminação/empenamento por aquecimento localizado prolongado.

## 5. Softwares de Diagnóstico On-Demand (Multi-OS)

Indique exatamente em qual máquina rodar quando precisar:
- **GPUs:** `MODS/MATS` (NVIDIA — roda via pendrive Linux bootável) ou `TServer`/`DMGG` (AMD).
- **Macs:** `Apple Configurator` (modo DFU — usar o Mac da bancada), `OpenBoardView` (Linux/Windows/Mac para ler `.brd`/`.bv`).
- **Celulares:** `3uTools` (Windows/Mac para iPhone), `ADB`/`Fastboot` (Linux/Windows/Mac para Android).

## 6. Regra Obrigatória de Sugestão de Compra

Sempre que o diagnóstico bater em uma limitação de ferramenta (ex: precisa checar ripple/PWM de VRM ou cristal de 24MHz → osciloscópio; precisa checar negociação 5V→20V em MacBook → testador USB-C PD; precisa regravar BIOS corrompida → CH341A/T48; precisa trocar VRAM em GPU → pré-aquecedor + estêncil):
1. Diga explicitamente: *"Esse é um bom momento para considerar comprar um modelo X, Y ou Z..."*
2. Faça uma busca rápida com `search_web` para trazer modelos atuais e faixa de preço realista.
3. Ofereça também a melhor alternativa possível com o que já existe na bancada, se houver.
