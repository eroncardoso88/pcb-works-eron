# Skill/Referência: DDR5 Laptop to Desktop Conversion

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=yJNybrvVwss
- **Categorias / Tags:** DDR5, SODIMM, UDIMM, Reballing BGA, 0.45mm, Estêncil, Fluxo, Térmica

## Por que esta referência é valiosa
Vídeo complementar (primeiro da série) focado nos detalhes operacionais do *reballing* de memórias DDR5 (8 chips de 2 GB Hynix A-die por módulo) e na montagem térmica dos módulos convertidos:
1. **Especificação exata das esferas:** Os ICs DDR5 utilizam esferas de solda *leaded* de **`0.45 mm`**. Com *jig* de reballing e estêncil sob o microscópio, cada chip leva cerca de **1 minuto** (sem estêncil é possível, mas muito demorado).
2. **Dois erros práticos evitáveis ao vivo:**
   - **Excesso de fluxo no PCB:** Colocar fluxo demais fez o primeiro chip deslocar/falhar e exigiu refazer o *reballing* daquele IC.
   - **Cutucar cedo demais (*nudge*):** Tocar no chip antes de toda a solda estar fundida tirou o primeiro chip do lugar; os outros 7 funcionaram de primeira esperando a fusão completa.
3. **Reflow individual das esferas no chip:** Segurar cada chip rebalado individualmente com temperatura baixa e velocidade de ar baixa até todas as esferas assentarem.
4. **Montagem de dissipadores genéricos (AliExpress "Water cube"):**
   - Descartar a fita/espuma adesiva inclusa ("horrível").
   - Aplicar *thermal pad* também sobre o **SPD hub** e na face traseira para apoiar mecanicamente sem cola.
   - Aplicar uma fina camada de **pasta térmica nos dois lados do thermal pad** (entre chip e pad, e entre pad e dissipador) quando não se confia na condutividade do pad genérico, viabilizando overclock estável até **7800 MT/s CL38** (em i9-14900K + Z790 Apex).

## Quando acionar na conversa
- Dúvida sobre qual **diâmetro de esfera** comprar para *reballing* de chips DDR5 (`0.45 mm`).
- Diagnóstico de falhas durante soldagem BGA de memórias (excesso de fluxo fazendo chip "nadar" ou toque prematuro com pinça).
- Montagem de dissipadores de RAM para overclock (como substituir fita adesiva ruim e melhorar transferência térmica de *thermal pads* genéricos).

## Momentos-Chave (Timestamps)
- `[00:07](https://www.youtube.com/watch?v=yJNybrvVwss&t=7s)` — Remoção dos 8 chips de 2 GB do SODIMM usando *hot plate* + estação de ar quente, limpeza com solda *leaded* + malha e álcool isopropílico.
- `[00:44](https://www.youtube.com/watch?v=yJNybrvVwss&t=44s)` — Reballing no *jig* com estêncil usando esferas *leaded* de **`0.45 mm`** e camada fina de fluxo (~1 min por chip sob microscópio).
- `[02:07](https://www.youtube.com/watch?v=yJNybrvVwss&t=127s)` — Fusão das esferas nos chips fora da placa usando baixa temperatura e baixo fluxo de ar.
- `[02:41](https://www.youtube.com/watch?v=yJNybrvVwss&t=161s)` — Preparo do PCB desktop e aplicação de fluxo: aviso sobre excesso de fluxo no 1º chip (`[03:12](https://www.youtube.com/watch?v=yJNybrvVwss&t=192s)`) e erro de tocar cedo demais (`[03:36](https://www.youtube.com/watch?v=yJNybrvVwss&t=216s)`).
- `[04:00](https://www.youtube.com/watch?v=yJNybrvVwss&t=240s)` — Transplante do chip SPD/BIOS dos SODIMMs para evitar regravação de BIOS/SPD.
- `[04:15](https://www.youtube.com/watch?v=yJNybrvVwss&t=255s)` — Montagem do dissipador com *thermal pads* + pasta térmica nos dois lados do pad, pad no **SPD hub** e descarte da fita de espuma original; resultado em **7800 MT/s CL38** (`[05:27](https://www.youtube.com/watch?v=yJNybrvVwss&t=327s)`).

## Adaptação para a Nossa Bancada
- **Ferramentas já disponíveis:** **MICROLONG 1080P** para centralizar o estêncil e alinhar os chips sem contorno no PCB; **YiHUA 8858 IV** (com ajuste de vazão de ar baixa para assentar as esferas sem soprá-las); **Quicko T12-942** + malha dessoldadora + álcool isopropílico para limpar os pads.
- **Limitações / Compras recomendadas (PENDENTES):** Necessita de **chapa pré-aquecedora (hot plate)** para remoção e soldagem simultânea no PCB DDR5, além de **jig + estêncil DDR5** e potinho de **esferas leaded `0.45 mm`**.
