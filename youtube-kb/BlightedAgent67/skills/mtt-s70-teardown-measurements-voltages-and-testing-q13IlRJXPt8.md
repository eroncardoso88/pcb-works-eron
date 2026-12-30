# Skill/Referência: MTT S70 Teardown, Measurements, Voltages, and Testing

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=q13IlRJXPt8
- **Categorias / Tags:** GPU, Moore Threads, MTT S70, MUSA, teardown, medições, resistência, tensão, MOSFET gated 12V, câmera térmica, drivers

## Por que esta referência é valiosa
- **Mapeamento de referência para placa rara (Moore Threads MTT S70):** Arquitetura MUSA (TSMC 12 nm, PCIe Gen 4 x16), com **7 chips Samsung GDDR6 de 1 GB (16 Gbps)**, **4 fases de Core** usando MOSFETs Alpha & Omega **`BLN3`** e **2 fases de Memória**.
- **Macete do 12 V lendo OL (Open Line) sem ser fusível aberto:** Ao medir resistência na entrada de 12 V do slot ou conector, a leitura de **OL** inicialmente confundiu o autor, mas ocorre porque **o trilho de 12 V é chaveado (*gated*) por um MOSFET** quando a placa está desligada — comportamento normal que evita falsos diagnósticos de trilha aberta.
- **Valores reais de resistência e tensão medidos na bancada:**
  - Resistência na memória (Samsung GDDR6): **23 Ω**
  - Resistência no trilho auxiliar tipo PEX (2 indutores): **3 Ω**
  - Consumo em bancada (alimentando 8-pin com **12 V**): **~0,9 A** em idle
  - Tensões ativas em idle: **12 V**, **~4,8–5 V**, **3,3 V**, **1,8 V**, **0,95 V** (presente em duas bobinas), além das fases de Memória e Core.
- **Comportamento térmico e limitações de software:** Na câmera térmica em bancada, o die praticamente não esquenta (~0,9 A total), enquanto as fases superiores de Core/Memória e duas fases no canto inferior direito aquecem levemente. Em sistema, pode haver incompatibilidade de POST com algumas placas-mãe, os drivers são em chinês e o **GPU-Z lê sensores/BIOS como Unknown**.

## Quando acionar na conversa
- Diagnóstico ou engenharia reversa de GPUs **Moore Threads (MTT S70 / MTT S80)** ou placas com comportamento desconhecido.
- Dúvida ao medir **OL (linha aberta)** no trilho de 12 V de uma GPU sem curto aparente (lembrar da possibilidade de **12 V *gated* por MOSFET** em vez de fusível queimado).
- Consulta rápida de referências de resistência para VRAM Samsung GDDR6 (~23 Ω) e identificação de MOSFETs `BLN3` da Alpha & Omega.

## Momentos-Chave (Timestamps)
- [00:44](https://www.youtube.com/watch?v=q13IlRJXPt8&t=44s) — Desmontagem da MTT S70: 11 parafusos traseiros + 5 do backplate e fixação frontal do cooler estilo CPU.
- [01:21](https://www.youtube.com/watch?v=q13IlRJXPt8&t=81s) — Identificação da VRAM: 7 módulos Samsung 1 GB (16 Gbps).
- [01:29](https://www.youtube.com/watch?v=q13IlRJXPt8&t=89s) — Leitura **OL** no 12 V do slot por ser *gated* via MOSFET; medições de **23 Ω** na memória Samsung e **3 Ω** no trilho tipo PEX.
- [02:19](https://www.youtube.com/watch?v=q13IlRJXPt8&t=139s) — Mapeamento do VRM: 4 fases de Core com MOSFETs Alpha & Omega `BLN3` e 2 fases de Memória.
- [02:41](https://www.youtube.com/watch?v=q13IlRJXPt8&t=161s) — Alimentação na fonte de bancada (~0,9 A) e leitura das tensões: **0,95 V** (2 bobinas), **1,8 V**, **12 V**, **4,8–5 V**, Memória e Core.
- [03:24](https://www.youtube.com/watch?v=q13IlRJXPt8&t=204s) — Assinatura na câmera térmica na bancada (core frio e aquecimento leve nas fases de VRM).
- [04:11](https://www.youtube.com/watch?v=q13IlRJXPt8&t=251s) — Incompatibilidade de POST em certas placas-mãe, drivers em chinês, GPU-Z com leituras *Unknown* e testes práticos de estabilidade/API (Superposition, Watch Dogs, CS2, Dota 2).

## Adaptação para a Nossa Bancada
- **100% Replicável com a Bancada Atual:**
  - Use o **multímetro** para mapear resistência das bobinas e checar se o 12 V é *gated* por MOSFET antes de condenar um fusível ou trilha.
  - Conecte a **Joyfox 30V/10A** em 12 V via chicote/adaptador 8-pin para conferir a corrente de repouso (~0,9 A) e medir todas as saídas de tensão (0,95 V, 1,8 V, 3,3 V, 5 V, Memória, Core).
  - Use a **NOYAFA térmica** para conferir o aquecimento leve das fases e o **MICROLONG 1080P** para ler marcações dos MOSFETs (`BLN3`) e códigos das memórias Samsung. Não exige osciloscópio nem pré-aquecedor para esta etapa de análise.
