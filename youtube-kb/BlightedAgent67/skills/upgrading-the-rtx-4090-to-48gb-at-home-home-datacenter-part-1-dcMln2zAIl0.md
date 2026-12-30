# Skill/Referência: Upgrading the RTX 4090 to 48GB at Home — Home Datacenter Part 1

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=dcMln2zAIl0
- **Categorias / Tags:** GPU, RTX 4090, Upgrade VRAM, 48GB, BGA, Reballing, GDDR6X, Transplante de Núcleo, IA

## Por que esta referência é valiosa
Explica por que a RTX 4090 não aceita upgrade nativo de VRAM como a série 20 ou a RTX 3070, exigindo uma PCB chinesa de fileira dupla (12 chips na frente + 12 atrás = 24 × 2 GB GDDR6X). Detalha ainda por que **não** se pode usar uma PCB de RTX 3090 (mesmo formato físico, mas a série 30 alimenta o barramento do núcleo com 1,8V contra 1,2V na série 40, o que mataria o die AD102). Traz macetes práticos de BGA: aplicar fluxo antes da dessolda para facilitar a limpeza posterior, cuidar da maior sensibilidade térmica dos chips GDDR6X de 2 GB frente aos de 1 GB, desconfiar de chips avulsos da China submetidos a calor extremo, e conferir a fusão com um leve toque de sonda odontológica durante o reflow.

## Quando acionar na conversa
- Dúvidas sobre upgrade de VRAM em RTX 4090 (24 GB para 48 GB) ou transplante de núcleo entre PCBs RTX 3090/4090.
- Procedimentos de reballing múltiplo de VRAM GDDR6X de 2 GB + GPU core em placas de alta densidade.
- Validação pós-solda BGA (checagem de resistências antes de energizar e teste rápido de vídeo antes da limpeza pesada).

## Momentos-Chave (Timestamps)
- `[00:08](https://www.youtube.com/watch?v=dcMln2zAIl0&t=8s)` — Explicação da PCB chinesa de fileira dupla (12 slots na frente e 12 atrás) necessária para 48 GB na RTX 4090.
- `[00:28](https://www.youtube.com/watch?v=dcMln2zAIl0&t=28s)` — Por que não usar PCB de RTX 3090: barramento de 1,8V na série 30 vs 1,2V na série 40 mataria o núcleo.
- `[00:49](https://www.youtube.com/watch?v=dcMln2zAIl0&t=49s)` — Uso de pré-aquecedor e aplicação de fluxo sob núcleo e memórias antes de dessoldar (facilita a limpeza posterior).
- `[01:52](https://www.youtube.com/watch?v=dcMln2zAIl0&t=112s)` — Reballing do núcleo: qualquer esfera que escape exige refazer o processo inteiro.
- `[02:10](https://www.youtube.com/watch?v=dcMln2zAIl0&t=130s)` — Alerta térmico: chips GDDR6X de 2 GB são muito mais sensíveis ao calor do que os de 1 GB; risco de chips vindos de doadoras chinesas.
- `[03:09](https://www.youtube.com/watch?v=dcMln2zAIl0&t=189s)` — Limpeza dos pads da PCB com malha dessoldadora para deixá-los o mais planos possível.
- `[03:21](https://www.youtube.com/watch?v=dcMln2zAIl0&t=201s)` — Soldagem com ar quente e toque leve com sonda odontológica para confirmar fusão da solda por baixo.
- `[03:56](https://www.youtube.com/watch?v=dcMln2zAIl0&t=236s)` — Medições obrigatórias de resistência antes de energizar após soldar núcleo e VRAM.
- `[04:46](https://www.youtube.com/watch?v=dcMln2zAIl0&t=286s)` — Estresse no Windows com Vulkan MemTest + FurMark simultâneos, GPU-Z mostrando 49.152 MB e Superposition.

## Adaptação para a Nossa Bancada
- **Medição e Inspeção:** Use o multímetro padrão para checar todas as resistências após a soldagem antes de ligar e o **MICROLONG 1080P** para alinhamento das esferas e inspeção dos pads planos com `AMTECH NC-559-ASM` e malha dessoldadora. Caso suspeite de curto ao energizar, limite corrente na **Joyfox 30V/10A** e inspecione com a **NOYAFA térmica**.
- **Soldagem / Limitações:** **Exige pré-aquecedor BGA e estênceis dedicados (AD102 + GDDR6X)** — *pendentes na bancada*. A **YiHUA 8858 IV** e a **Quicko T12-942** sozinhas não dão conta de aquecer uniformemente uma PCB multicamadas de RTX 4090 com 24 chips BGA sem risco de delaminação ou morte do die/VRAM. *Esse é um bom momento para considerar comprar um pré-aquecedor BGA (ex: chapa pré-aquecedora ou estação infravermelho/BGA) e kit de estênceis antes de tentar transplantes de núcleo e 24 chips.*
