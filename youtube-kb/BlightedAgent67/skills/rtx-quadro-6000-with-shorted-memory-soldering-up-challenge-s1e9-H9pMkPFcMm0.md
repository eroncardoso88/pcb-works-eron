# Skill/Referência: RTX Quadro 6000 With Shorted Memory... — Soldering Up Challenge S1E9

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=H9pMkPFcMm0
- **Categorias / Tags:** GPU, Quadro RTX 6000, TU102, Curto em Memória, Curto 1.8V, Injeção de Tensão, Underfill, PCB Trincada, MATS/MODS

## Por que esta referência é valiosa
Um verdadeiro caso de estudo sobre múltiplas falhas simultâneas e enganosas em GPUs Turing (TU102): (1) curto simultâneo na memória e no 1,8V causado por um único chip GDDR6 (salvo via injeção de 1V @ 1A + câmera térmica antes de condenar o núcleo); (2) cuidados com underfill rígido nos 4 chips inferiores (ao aquecer um, os outros estufam, exigindo remoção e limpeza total de todos, além de medir os dois barramentos internos separados de cada chip GDDR6 fora da placa); (3) regra de compatibilidade HC16 substituindo HC14 (pode usar mais rápido, nunca mais lento); (4) isolamento de curto no sinal Enable de 1,8V removendo resistor série antes da porta AND; (5) detecção de **PCB trincada** na região do gancho do slot PCIe que funcionava no riser/virada mas causava curto de 3,3V no slot x16; e (6) bobina (indutor) aberta alimentando o VCC da porta AND do PWM da ventoinha.

## Quando acionar na conversa
- GPU com curto simultâneo em FBVDDQ (memória) e 1,8V (como validar se é apenas um chip de VRAM antes de descartar o núcleo).
- Remoção de chips de VRAM com underfill duro de fábrica e diagnóstico de erro persistente no MATS/MODS após reballing (resíduo de cola impedindo assentamento).
- Placa que liga e dá vídeo no riser ou fora do gabinete, mas causa curto de 3,3V / desliga a placa-mãe quando inserida no slot PCIe x16.
- Falha de Enable de 1,8V ou PWM de fan sem VCC na porta AND (indutor aberto medindo MΩ em vez de 0 Ω).

## Momentos-Chave (Timestamps)
- `[00:55](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=55s)` — Quadro 6000 com curto na memória e no 1,8V (estatisticamente 90% núcleo morto, mas vale testar com térmica).
- `[01:30](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=90s)` — Injeção de 1V @ 1A + câmera térmica revela metade superior de um chip GDDR6 aquecendo em ambos os rails.
- `[01:59](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=119s)` — Underfill duro nos 4 chips inferiores faz os vizinhos estufarem ao aquecer; remoção da cola e checagem pós-remoção confirmam fim do curto.
- `[03:32](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=212s)` — Medição fora da placa: chips GDDR6 têm dois barramentos separados em paralelo na PCB; medir ambos + linha de 1,8V.
- `[04:04](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=244s)` — Regra de velocidade GDDR6: chip HC16 (16 Gbps) pode substituir HC14 (14 Gbps), nunca o inverso.
- `[06:09](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=369s)` — Diagnóstico de ausência de 1,8V (160 mA de consumo, 5V Power Good presente, EN = 0V) usando esquema de 2080 Ti como referência.
- `[06:54](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=414s)` — Remoção de resistor série para isolar de qual lado (porta AND vs transistor) está o curto na linha de Enable.
- `[08:35](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=515s)` — Alerta: injetar 1,5V direto na saída do transistor NPN (`K72`) confirma que o problema é o Enable, mas pode danificar o próprio transistor.
- `[10:31](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=631s)` — Erro persistente no canal 0 no MATS/MODS após reballing causado por resto de cola (underfill) sob o chip.
- `[11:11](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=671s)` — Placa entra em curto nos 3,3V apenas quando conectada ao riser/slot x16; fita isolante nos pinos de dados ajuda a isolar o setor.
- `[11:33](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=693s)` — Injeção de 1V @ 3A nos 3,3V com câmera térmica revela trinca interna na PCB próxima à trava do slot PCIe.
- `[12:50](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=770s)` — Ventoinha parada com PWM em 0V mesmo com sinal entrando na porta AND.
- `[13:26](https://www.youtube.com/watch?v=H9pMkPFcMm0&t=806s)` — Causa real do PWM morto: 0V no pino VCC da porta AND por causa de uma bobina/indutor aberto (lendo MΩ oscilantes).

## Adaptação para a Nossa Bancada
- **Injeção de Tensão e Térmica:** A **Joyfox 30V/10A** (ajustada com precisão para 1V @ 1A ou 1V @ 3A) + **NOYAFA térmica** reproduzem exatamente o diagnóstico de curto na VRAM/1.8V, no transistor `K72` e na trinca de 3,3V.
- **Inspeção e Diagnóstico:** O **MICROLONG 1080P** é indispensável para inspecionar resíduos de underfill antes do reballing e trincas próximas ao PCIe; o **OpenBoardView** (no Linux/Windows/Mac) e testes **MATS/MODS** (Linux) atendem perfeitamente à verificação por canal de memória.
- **Limitações de Retrabalho BGA:** Remover e rebalar 4 chips GDDR6 colados com underfill rígido exige **pré-aquecedor BGA e estêncil GDDR6** (*pendentes na bancada*) para evitar estufar chips vizinhos ou arrancar pads com a **YiHUA 8858 IV** sozinha. *Esse é um bom momento para considerar comprar um pré-aquecedor BGA e estênceis de memória antes de encarar reparos de VRAM com underfill.*
