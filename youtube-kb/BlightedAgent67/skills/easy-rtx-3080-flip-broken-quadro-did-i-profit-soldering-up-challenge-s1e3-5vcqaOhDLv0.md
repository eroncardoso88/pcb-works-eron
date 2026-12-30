# Skill/Referência: Easy RTX 3080 Flip + Broken Quadro: Did I Profit? — Soldering Up Challenge S1E3

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=5vcqaOhDLv0
- **Categorias / Tags:** GPU, RTX 3080, RTX Quadro 6000, RTX 2080 Ti, power sequence, PWM, PEX, FBVDDQ, VCore, MSVDD, NVVDD, boardview, componente arrancado, osciloscópio

## Por que esta referência é valiosa
O vídeo reúne dois fluxos práticos muito úteis:
1. **Referências reais de resistência e lógica "reversa" na *power sequence* (RTX 3080):** `1.8V` em `~1 kΩ` ou maior, `FBVDDQ` em `~50 Ω` (subindo), `PEX` entre `5–10 Ω` (até `3 Ω` aceitável), e `NVVDD`/`MSVDD` (VCore) abaixo de `1 Ω` (`0.1 Ω` ou `0.0x Ω` — lendo `0 Ω` em multímetro comum). Como `PEX` é o último trilho a subir, confirmar `PEX` presente + aquecimento uniforme na câmera térmica valida rapidamente quase toda a sequência.
2. **Estratégia de reparo em placa com múltiplos componentes arrancados (RTX Quadro 6000 sem boardview):**
   - Usar o esquemático/boardview e placa doadora de **RTX 2080 Ti** (mesmo core TU102, mudando apenas de 11 para 12 chips de VRAM) para identificar valores ausentes.
   - **Regra de ouro antes de reballing:** **resistores arrancados ou abertos atrás dos chips de VRAM** causam erros de memória — sempre inspecione e reponha esses resistores antes de condenar BGA de memória ou core.
   - **Priorização de capacitores:** não perca tempo repondo capacitores de filtro/desacoplamento (identificáveis por terem um dos pads no GND) antes de confirmar que o core está vivo. Já capacitores de **bootstrap** e de **feedback** do controlador PWM/buck são obrigatórios antes de energizar.
   - Na medição de VRAM da Quadro 6000, módulos **Samsung** mediram `13 Ω` (contra `~60 Ω` típicos de Micron/Hynix).

## Quando acionar na conversa
- Triagem rápida de rails de alimentação em GPUs RTX série 20/30 (`12V`, `5V`, `1.8V`, `NVVDD`, `MSVDD`, `FBVDDQ`, `PEX`).
- GPUs sem backplate com componentes SMD arrancados, trincados ou raspados atrás do PCB (especialmente Quadro/RTX Turing sem boardview exato).
- Dúvida sobre quais capacitores SMD arrancados precisam ser repostos imediatamente (*bootstrap*/*feedback*) versus os que podem ficar para o final (desacoplamento/filtro ao GND).
- Pós-troca de controlador PWM quando é necessário confirmar que todas as fases estão chaveando e dividindo carga por igual.

## Momentos-Chave (Timestamps)
- [00:11](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=11s) — Medições de referência na RTX 3080 (`12V`, `3.3V`, `5V`, `1.8V ~1 kΩ`, memória `~50 Ω`, `PEX 3–10 Ω`, `NVVDD/MSVDD < 1 Ω`).
- [00:57](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=57s) — Checagem "de trás para frente" na *power sequence*: validar `PEX` + inspeção rápida com câmera térmica para confirmar aquecimento uniforme.
- [01:56](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=116s) — Validação no Windows: GPU-Z (`x16`), HWiNFO com temperatura individual por chip GDDR6X/GDDR7, Superposition, FurMark e Vulkan MemTest.
- [02:42](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=162s) — Dica de compatibilidade: PCB da RTX 3080 Ventus e RTX 3090 Ventus compartilham o mesmo layout/cooler.
- [03:49](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=229s) — Uso de boardview/esquemático e placa doadora de RTX 2080 Ti para reparar uma RTX Quadro 6000 (mesmo core, 12 chips vs 11).
- [04:13](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=253s) — Triagem de danos mecânicos: componentes apenas lascados (e pads vazios de fábrica) vs diodos/transistores com terminais soltos ou quebrados.
- [04:58](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=298s) — Alerta crítico: resistores arrancados atrás das VRAMs causam erros de memória e devem ser checados antes de qualquer reballing.
- [06:30](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=390s) — Referência de resistência de memória na Quadro 6000: Samsung `13 Ω` vs Micron/Hynix `~60 Ω`.
- [07:03](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=423s) — Técnica de remoção/solda do controlador PWM em PCB de GPU sem pré-aquecedor (paciência contra dissipação térmica da placa, estanho com chumbo e ponta fina no ferro).
- [09:46](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=586s) — Confirmação de soldagem de resistor SMD pelo retorno elástico (tensão superficial) no ar quente + toque com ferro de solda.
- [10:23](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=623s) — Regra prática para diferenciar capacitores de filtro (um lado GND — repor só depois do teste de vídeo) de capacitores críticos (*bootstrap* e *feedback*).
- [11:31](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=691s) — Validação pós-troca de PWM: equilíbrio térmico das fases na câmera térmica + verificação das formas de onda de cada fase com osciloscópio.
- [12:30](https://www.youtube.com/watch?v=5vcqaOhDLv0&t=750s) — Dificuldade térmica ao soldar capacitores ligados diretamente aos planos largos de GND e VCore.

## Adaptação para a Nossa Bancada
- **Inspeção visual e térmica:** usar o **MICROLONG 1080P** para mapear componentes arrancados/lascados e terminais trincados de diodos/MOSFETs; usar a **NOYAFA térmica** durante os primeiros segundos de energização (alimentando/limitando corrente com a **Joyfox 30V/10A** quando aplicável) para verificar se todas as fases do VCore e memórias aquecem de forma homogênea.
- **Soldagem e massa térmica:** o autor destaca que placas de GPU dissipam muito calor sem pré-aquecedor e que capacitores no plano de GND/VCore são duros de fundir. Com nossa **YiHUA 8858 IV** e **Quicko T12-942** (que hoje possui apenas 1 ponta T12), pré-aqueça a região com fluxo `AMTECH NC-559-ASM` e use estanho com chumbo para baixar o ponto de fusão; se houver troca frequente de PWMs QFN ou muitos capacitores no plano terra, **esse é um bom momento para considerar comprar pontas T12 variadas (faca/chanfrada e fina) e uma chapa pré-aquecedora**.
- **Osciloscópio (Pendente):** em `11:41`, o autor valida cada fase após trocar o PWM com um **osciloscópio** (não disponível ainda na bancada). Sem ele, dependemos da NOYAFA térmica para checar se alguma fase ficou fria ou sobrecarregada; em trocas recorrentes de PWM/DrMOS, **esse é um bom momento para considerar comprar um osciloscópio de bancada**.
- **Boardview gratuito:** baixar `OpenBoardView` e o boardview gratuito da RTX 2080 Ti no PC Windows/Linux quando chegar uma Quadro/Turing sem esquema próprio.
