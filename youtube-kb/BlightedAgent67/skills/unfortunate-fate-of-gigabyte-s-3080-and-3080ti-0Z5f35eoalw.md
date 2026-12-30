# Skill/Referência: Unfortunate Fate of Gigabyte's 3080 and 3080ti

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=0Z5f35eoalw
- **Categorias / Tags:** GPU, Gigabyte, RTX 3080, RTX 3080 Ti, VRM, MOSFET, NVVDD, Curto/Fuga, Câmera Térmica, Defeito Crônico

## Por que esta referência é valiosa
Documenta um **defeito crônico de projeto/fábrica** nas primeiras revisões das **Gigabyte RTX 3080 e RTX 3080 Ti** (corrigido apenas em revisões posteriores):
1. **Causa raiz escondida na traseira do PCB:** Existe um capacitor extra na parte traseira da placa, no circuito de *feedback* da **3ª fase (VRM) de cima para baixo**, que sobrecarrega especificamente esse 3º MOSFET de NVVDD e encurta sua vida útil.
2. **Armadilha de diagnóstico:** Mesmo após trocar o fusível aberto (`10 kΩ`) e o MOSFET furado, se você **não remover esse capacitor extra**, o MOSFET substituto volta a esquentar mais que os vizinhos (visível na câmera térmica) e queimará novamente.
3. **Referências de resistência medidas na placa saudável/sem curto:**
   - Fusível queimado lendo `10 kΩ`; fusível bom próximo de `0 Ω`.
   - Linhas OK: 12V após fusível (capacitância subindo), 5V (`kΩ`), 1.8V (`kΩ`), 12V do slot PCIe (`kΩ`), 3.3V, FBVDDQ (memória) e **PEX (`5 a 10 Ω` esperado)**.
4. **MOSFET que não fechou curto franco:** Mesmo com furo no encapsulamento e solda espremida por baixo, a linha de 12V não acusava curto total; a energização com **câmera térmica** revelou o 3º MOSFET acendendo na hora.
5. **Técnica mecânica para MOSFET craterizado:** Quando o MOSFET derreteu/estufou e fundiu parte do pacote no pad, usar uma **micro-retífica (grinding pen)** para desbastar o canto danificado antes de aplicar ar quente, protegendo capacitores eletrolíticos vizinhos com **pedaços de lata de refrigerante** (escudo térmico).
6. **Validação pós-remoção do capacitor:** Conferência térmica (todos os MOSFETs de NVVDD aquecendo por igual) + **osciloscópio** na saída das fases confirmando formas de onda idênticas.

## Quando acionar na conversa
- Qualquer **Gigabyte RTX 3080 ou RTX 3080 Ti** que chegue morta, com fusível de 12V aberto ou com o **3º MOSFET do VRM (de cima para baixo)** queimado/furado.
- Casos de MOSFET de VRM que aquece mais do que as outras fases mesmo após substituição por peça nova.
- Referência rápida de impedância esperada na linha **PEX (5–10 Ω)** em GPUs Ampere.

## Momentos-Chave (Timestamps)
- `[00:00](https://www.youtube.com/watch?v=0Z5f35eoalw&t=0s)` — Explicação do defeito de fábrica nas Gigabyte 3080 / 3080 Ti: capacitor extra na traseira no *feedback* do 3º VRM de cima para baixo.
- `[00:24](https://www.youtube.com/watch?v=0Z5f35eoalw&t=24s)` — Medições de resistência: fusível em `10 kΩ` (aberto), 12V, 5V, 1.8V, 12V PCIe, 3.3V, memória e PEX (`5–10 Ω` de referência).
- `[01:17](https://www.youtube.com/watch?v=0Z5f35eoalw&t=77s)` — Energização sem curto franco e identificação imediata do 3º MOSFET aquecendo na câmera térmica.
- `[01:38](https://www.youtube.com/watch?v=0Z5f35eoalw&t=98s)` — Troca do fusível e proteção dos capacitores eletrolíticos com chapas cortadas de lata de alumínio.
- `[01:58](https://www.youtube.com/watch?v=0Z5f35eoalw&t=118s)` — Desbaste do MOSFET furado com *grinding pen* (micro-retífica) + remoção com ar quente e limpeza dos pads para o novo CI assentar plano.
- `[02:55](https://www.youtube.com/watch?v=0Z5f35eoalw&t=175s)` — Nova inspeção térmica após trocar o MOSFET: o 3º MOSFET ainda brilha mais que os vizinhos por causa do capacitor na traseira.
- `[03:23](https://www.youtube.com/watch?v=0Z5f35eoalw&t=203s)` — Localização e remoção do capacitor extra na traseira da placa, igualando a temperatura dos MOSFETs de NVVDD.
- `[03:32](https://www.youtube.com/watch?v=0Z5f35eoalw&t=212s)` — Conferência com osciloscópio na saída das fases confirmando formas de onda iguais entre todos os VRMs.

## Adaptação para a Nossa Bancada
- **Diagnóstico e mecânica (muito forte na nossa bancada!):**
  - Usar multímetro padrão para checar os fusíveis e as linhas (incluindo PEX em 5–10 Ω).
  - Usar a fonte **Joyfox 30V/10A** (limitando corrente para proteção!) combinada com a câmera térmica **NOYAFA** para flagrar o 3º MOSFET aquecendo e, depois do reparo, confirmar que todas as fases operam na mesma temperatura.
  - Já possuímos **mini retífica** no kit de bancada para desbastar MOSFETs craterizados, **Quicko T12-942** + **YiHUA 8858 IV** para fusível/capacitor traseiro, e podemos cortar lata de refrigerante como escudo térmico para os eletrolíticos.
- **Limitações / Compras recomendadas (PENDENTES):**
  - **Pré-aquecedor:** Para sacar e soldar MOSFETs de potência (DrMOS) em PCB multicamada de RTX 3080 Ti com planos de cobre espessos, a **YiHUA 8858 IV** sozinha sofre bastante; um pré-aquecedor evita estresse térmico.
  - **Osciloscópio:** Como o próprio vídeo demonstra aos `03:32`, a confirmação definitiva de que o *balanceamento* das fases de NVVDD voltou ao normal após remover o capacitor exige um **osciloscópio** medindo os pulsos PWM na saída de cada fase.
