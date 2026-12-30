# Skill/Referência: CMP170HX PCIE x16 Unlock Tutorial (Minimal Tools)

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=jUuL5SI6FKw
- **Categorias / Tags:** GPU, CMP 170HX, PCIe x16 unlock, capacitores de acoplamento, solda mínima, modo diodo, continuidade, IA

## Por que esta referência é valiosa
Ensina passo a passo o desbloqueio físico de largura de banda PCIe (`x4` -> **`x16`**) na placa de mineração/IA **Nvidia CMP 170HX** usando **ferramentas mínimas** (apenas ferro de solda, pinça, fluxo, estanho com chumbo e microscópio), além de detalhar um método de **validação elétrica dupla** que garante que todas as 12 lanes adicionadas funcionam antes mesmo de montar a placa num PC:
1. **A modificação:** de fábrica, a CMP 170HX vem com apenas 4 lanes PCIe populadas no verso do PCB; o unlock consiste em soldar os **capacitores de acoplamento AC** (retirados de placas doadoras, ex: RTX 4090 ou GPUs antigas) nos pads vazios das 12 lanes restantes.
2. **Macete de desmontagem da CMP 170HX:** além dos 9 parafusos traseiros e 4 no espelho I/O, o PCB trava no conector de energia — é preciso remover o **parafuso Phillips que prende o conector de força ao suporte metálico** e alavancar para o PCB deslizar. (Detalhe curioso: a placa usa **IHS** metálico no die, não die exposto).
3. **Validação elétrica dupla indispensável (entendendo por que continuidade direta no capacitor não funciona):**
   - **Modo Diodo (ponta no GND, outra ponta NO TOPO do capacitor):** testa o caminho através do PCB até o **core**; todas as lanes devem apresentar a mesma queda de tensão (`OL` = solda fria, trilha aberta ou falha no core).
   - **Modo Continuidade (uma ponta no *gold finger* PCIe correspondente, outra no lado do capacitor voltado ao slot):** testa o caminho até o conector PCIe (medir através do capacitor com continuidade daria sempre `OL` porque o capacitor bloqueia DC!).

## Quando acionar na conversa
- Modificação de **CMP 170HX** (ou outras placas capadas em `x4`/`x8`) para desbloqueio PCIe `x16` visando IA/LLM local ou computação.
- Dúvida sobre como testar eletricamente **capacitores de acoplamento PCIe** (ou linhas de dados de alta velocidade com capacitor em série) usando apenas multímetro em modo diodo e continuidade.
- Soldagem de capacitores SMD minúsculos (0201/0402) apenas com ferro de solda, sem usar estação de ar quente.

## Momentos-Chave (Timestamps)
- [00:00](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=0s) — Visão geral do mod: popular os pads das 12 lanes PCIe vazias no verso da CMP 170HX (de fábrica só 4 lanes têm capacitores).
- [00:20](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=20s) — Dica de desmontagem: 9 parafusos atrás + 4 no I/O + **parafuso Phillips do conector de energia** + surpresa do IHS no die.
- [00:58](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=58s) — Referência das bobinas de memória na versão 10GB Samsung (Samsung tende a ter resistência mais baixa que Hynix/Micron).
- [01:26](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=86s) — Extração de capacitores de placa doadora (RTX 4090) e execução apenas com ferro de solda e pinça (ferramentas mínimas).
- [02:13](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=133s) — Técnica de soldagem com ferro (para destros): fluxo rosin-based + estanho com chumbo (*leaded*) nos pads, soldar primeiro o lado esquerdo e depois o direito.
- [03:46](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=226s) — Alinhamento estético opcional com ar quente após soldar todas as lanes.
- [03:58](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=238s) — **Teste 1 (Modo Diodo):** ponta no GND + topo do capacitor para validar conexão até o core (leituras iguais; `OL` = defeito).
- [04:41](https://www.youtube.com/watch?v=jUuL5SI6FKw&t=281s) — **Teste 2 (Continuidade):** *gold finger* PCIe até o lado correspondente do capacitor (explicando por que não se mede continuidade de um lado a outro do capacitor).

## Adaptação para a Nossa Bancada
- **100% executável com os equipamentos atuais da bancada!**
  - **MICROLONG 1080P:** substitui perfeitamente o microscópio digital mencionado pelo autor como indispensável para enxergar e limpar pontes entre esses capacitores minúsculos.
  - **Quicko T12-942 + fluxo `AMTECH NC-559-ASM` (ou `IMPLASTEC RMA-233`) + pinça de precisão:** executa toda a soldagem com o método de pré-estanhar e soldar primeiro o terminal esquerdo. (Se achar a ponta única atual da Quicko larga demais para capacitores 0201 lado a lado, **esse é um bom momento para considerar comprar uma ponta T12 fina tipo JL02/ILS/BC1**).
  - **YiHUA 8858 IV:** opcional apenas no final com vazão mínima para autoalinhamento estético pela tensão superficial, se desejar.
  - **Multímetro padrão:** executa integralmente os dois testes elétricos (Modo Diodo no topo do capacitor vs GND, e Continuidade do lado externo até os *gold fingers*).
- **Equipamentos extras:** não exige pré-aquecedor, osciloscópio nem estêncil.
