# Skill/Referência: EVGA's 3090 "Red Light of Death": Can it be fixed? — Soldering Up Challenge S1E7

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=iR4IfMXjE0A
- **Categorias / Tags:** GPU, RTX 3090, EVGA FTW3, Red Light of Death, curto 12V, fusível, MOSFET, PMIC, câmera térmica, NVVDD, PTM, thermal pads

## Por que esta referência é valiosa
- **Isolamento de curto High-Side com vazamento para o núcleo (NVVDD):** Ao injetar 1 V (2,5 A) nos 12 V para localizar um MOSFET em curto, frequentemente o die da GPU também esquenta devido a um vazamento de ~0,6 V (600 mV) para o trilho do núcleo. O macete de ouro é **aterrar o trilho NVVDD (VCore) ao GND com a pinça ou soldando um fio temporário** — isso zera o vazamento para a GPU e faz apenas o MOSFET defeituoso brilhar intensamente na câmera térmica, sem precisar subir a tensão e arriscar o silício.
- **Padrão de falha específico da EVGA 3080/3090 FTW3:** Quando um MOSFET entra em curto e queima o fusível de 12 V nessas placas, o CI de gerenciamento de energia (**PMIC**) quase sempre queima junto. O sintoma clássico em software de um PMIC danificado (ou com resistor deslocado ao redor) é monitoramento absurdo no GPU-Z, como 1.000 V ou 150 W–300 W de consumo em idle pelo slot PCIe.
- **Triagem de placa já mexida:** Conferir adesivo de "QC OK" (recondicionada), aspecto da solda e **date code** dos MOSFETs (ex.: um CI com código começando com `1` enquanto os originais começam com `0`).
- **Valores reais de referência (EVGA 3090 FTW3):** Memória ~40 Ω, PEX ~4,3 Ω; thermal pads de **2 mm** na memória (frente e verso), **1 mm** nos indutores/bobinas do VRM e **3 mm** nos MOSFETs; folha **PTM** no núcleo (recomendada para GPUs com 3x 8-pin ou >400 W TDP, exigindo **8 a 10 ciclos térmicos** de burn-in para atingir delta estável de ~12–13 °C).

## Quando acionar na conversa
- EVGA RTX 3080 / 3090 FTW3 com LED vermelho próximo aos conectores de energia (*Red Light of Death*), fusível aberto ou curto na linha de 12 V.
- Injeção de tensão nos 12 V em que o núcleo da GPU começa a esquentar junto com um DrMOS/MOSFET (suspeita de MOSFET high-side em curto vazando para VCore).
- Placa dá vídeo após reparo de VRM, mas GPU-Z reporta potência irreal (150 W–300 W em idle no slot PCIe) ou tensão anômala.
- Dúvida sobre espessura de thermal pads na EVGA 3090 FTW3 ou procedimento de cura (*burn-in*) de PTM7950/folha PTM.

## Momentos-Chave (Timestamps)
- [00:21](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=21s) — Medições de resistência: curto nos 12 V com fusível queimado; memória em 40 Ω, PEX em 4,3 Ω e 1,8 V / 5 V / slot OK.
- [00:50](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=50s) — Ponte temporária de solda no fusível queimado e injeção de 1 V / 2,5 A pelo conector 8-pin com câmera térmica.
- [01:14](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=74s) — Identificação de vazamento de 0,6 V (600 mV) no núcleo e macete de aterrar o NVVDD ao GND (pinça ou fio) para isolar o MOSFET na térmica.
- [01:47](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=107s) — Detecção de MOSFET já substituído anteriormente (solda não original e date code diferente).
- [02:36](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=156s) — Técnica de pressionar os MOSFETs no microscópio para expulsar excesso de solda e finalizar as bordas com o ferro.
- [04:36](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=276s) — Alerta sobre EVGA 3080/3090 FTW3: curto de 12 V / MOSFET costuma destruir o PMIC (gerando leituras anômalas no GPU-Z).
- [05:49](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=349s) — Diagnóstico pós-montagem: GPU-Z marcando 150 W em idle no slot PCIe causado por resistor esbarrado/mal soldado durante o retrabalho.
- [07:06](https://www.youtube.com/watch?v=iR4IfMXjE0A&t=426s) — Espessuras exatas de thermal pads na EVGA 3090 FTW3 (2 mm VRAM frente/verso, 1 mm indutores, 3 mm MOSFETs) + aplicação de PTM e 8–10 ciclos de burn-in no FurMark.

## Adaptação para a Nossa Bancada
- **Injeção e Térmica:** A fonte **Joyfox 30V/10A** aplica exatamente 1 V com limite de 2,5 A (após pingo de solda temporário no fusível e usando conector 8-pin de teste), enquanto a câmera térmica **NOYAFA** identifica o MOSFET em curto após aterrar o NVVDD com a pinça ou fio fino.
- **Inspeção e Solda de SMD:** O **MICROLONG 1080P** é essencial para conferir as bordas do MOSFET e detectar resistores/capacitores deslocados (como o que causou 150 W no slot PCIe). A **Quicko T12-942** com fluxo `AMTECH NC-559-ASM` resolve bem fusível, PMIC e passivos (aquecendo levemente a área com a **YiHUA 8858 IV** quando o plano de 12 V/GND roubar calor).
- **Equipamentos Pendentes (Sugestão de Compra):** Placas grandes e densas como a RTX 3090 dissipam muito calor na troca de DrMOS/MOSFETs; a **YiHUA 8858 IV** sozinha sofre sem **chapa pré-aquecedora** (vale considerar compra para retrabalho de VRM/BGA em GPUs high-end). Além disso, em `05:35` o autor usa um **osciloscópio** para validar o PWM de todas as fases antes de plugar no PC — ponto ideal para sinalizar aquisição de osciloscópio quando houver dúvida de fase inativa.
