# Skill/Referência: How I Beat Hardware Prices With Broken Parts

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=MnLxoM5S-LY
- **Categorias / Tags:** Placa-mãe, Soquete LGA, GPU, RTX 3080, Sequência de Energia, 1.8V, CPU, i9-13900K, DDR4, B-die, Undervolt

## Por que esta referência é valiosa
Demonstra um fluxo completo de diagnóstico e recuperação de hardware comprado com defeito: desentortamento de pinos em soquete Z690 (regra de ouro: mínimo de dobras possíveis para não quebrar por fadiga), identificação de RAM Samsung B-die em pentes OEM verdes (`5WB` sob o microscópio), reparo de uma RTX 3080 Dell sem tensão de 1,8V causado por CI sequenciador de 3,3V defeituoso (com pino Enable em 0V no buck de 1,8V e câmera térmica fria), recuperação de CI SMD tombado usando solda com chumbo, estabilização de um i9-13900K degradado travando all-core + desativando E-cores para ficar abaixo de 1,35V, e undervolt + OC na GPU (856 mV @ 1900 MHz).

## Quando acionar na conversa
- Reparo de pinos tortos em soquete LGA de placa-mãe (Z690/LGA1700) e triagem segura antes de inserir CPU boa.
- GPU RTX série 30 sem 1,8V (e consequentemente sem VCore/NVVDD, MSVDD, VRAM e PEX), onde a câmera térmica não mostra nada aquecendo.
- Identificação de CI arrancado/danificado mecanicamente e soldagem pino a pino com solda com chumbo.
- Estabilização paliativa de Intel Core i9 de 13ª/14ª geração degradado e ajuste fino de undervolt em RTX 3080.

## Momentos-Chave (Timestamps)
- `[00:21](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=21s)` — Desentortando pinos no soquete Z690 sob microscópio; alerta sobre fadiga do metal e inspeção de detritos no soquete.
- `[02:49](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=169s)` — Medições de resistência (12V vs GND e VCore) que devem ser feitas antes de energizar a placa-mãe e testar com CPU boa.
- `[04:18](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=258s)` — Inspeção dos chips de memória RAM sob microscópio: código `5WB` da Samsung indica DDR4 Samsung B-die.
- `[05:10](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=310s)` — Medições de referência na RTX 3080 Dell: 1,8V (1,8 kΩ), Memória (64 Ω) e PEX (6,8 Ω).
- `[05:37](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=337s)` — GPU tem 12V e 5V mas falta 1,8V; câmera térmica não acusa aquecimento (não há curto, é falta de habilitação).
- `[05:58](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=358s)` — Medição do pino Enable no buck de 1,8V (0V e não puxado para baixo); checagem do Power Good do buck de 5V.
- `[07:13](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=433s)` — Identificação de CI deslocado/arrancado pelos pads "afiados" e ressoldagem pino a pino com fluxo e solda com chumbo.
- `[07:58](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=478s)` — Diagnóstico no CI sequenciador de 3,3V: tem 5V e EN, mas saída 3,3V em 0,01V; troca por doadora restaura 1,7A de consumo e todos os rails.
- `[10:56](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=656s)` — i9-13900K degradado batendo 1,538V em stock; estabilizado em 5,1 GHz all-core, E-cores off, VCore < 1,35V e 1h de OCCT.
- `[11:55](https://www.youtube.com/watch?v=MnLxoM5S-LY&t=715s)` — Undervolt/OC na RTX 3080: 856 mV @ 1900 MHz +800 MHz na VRAM (+4–5% de performance no mesmo limite de energia).

## Adaptação para a Nossa Bancada
- **Totalmente aplicável com a bancada atual:** O **MICROLONG 1080P** + pinças de precisão resolvem o desentortamento de pinos LGA e a inspeção de pads arrancados/código de ICs RAM.
- **Diagnóstico de GPU:** Use o multímetro para checar resistências (12V, 5V, 1.8V, FBVDDQ, PEX) e o Enable do buck de 1,8V; use a **Joyfox 30V/10A** (em 12V) junto com a **NOYAFA térmica** para confirmar se a placa está "fria" (falta de Enable) ou com curto.
- **Soldagem:** A **Quicko T12-942** com fluxo `AMTECH NC-559-ASM` e a **YiHUA 8858 IV** dão conta da ressoldagem pino a pino do CI sequenciador de 3,3V e da troca de capacitores SMD de filtragem (não exige pré-aquecedor nem osciloscópio para este caso).
