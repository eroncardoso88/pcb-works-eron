# Skill/Referência: I Turned Laptop DDR5 in Desktop DDR5 and then Overclocked It

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=bpT5CdOBNDU
- **Categorias / Tags:** DDR5, SODIMM, UDIMM, BGA, Reballing, Hynix A-die, SPD, Overclock

## Por que esta referência é valiosa
Demonstra a engenharia reversa prática e econômica de converter módulos **DDR5 SODIMM** de notebook (32 GB SK Hynix 5600 — chips **Hynix A-die**, os mesmos de kits desktop 7200+ MT/s) em módulos **UDIMM desktop** de alto desempenho usando PCBs em branco do AliExpress:
1. **Fluxo térmico de remoção em DDR5:** O pré-aquecedor foi ajustado para **230 °C** para fundir a solda *lead-free* de fábrica (~220 °C) e remover os 8 ICs + chip **SPD/BIOS** de cada módulo.
2. **Transferência do chip SPD/BIOS original:** Soldar o chip SPD retirado do próprio SODIMM evita a necessidade de regravador externo ou placa-mãe específica (como ASUS Maximus com canal desabilitado via software) para gravar o perfil SPD.
3. **Controle rigoroso de fluxo e limpeza nos dedos dourados:** Aplicar uma camada **fina** de fluxo com pincel antes do *reballing* (pouco fluxo impede a fusão; excesso gera pontes entre esferas). Ao estanhar o PCB novo com solda *leaded*, ter extremo cuidado com os contatos dourados (*gold fingers*) — caso caia solda neles, remover completamente com malha dessoldadora.
4. **Soldagem sem serigrafia e checagem antes de ligar:** PCBs genéricos frequentemente não têm marcação de contorno dos BGAs (alinhamento visual cuidadoso + pré-aquecedor a ~200 °C + ar quente + teste de recuo com ponta fina). Antes de energizar, medir todos os capacitores dos **3 trilhos de alimentação (power rails)** do módulo DDR5 para descartar curtos.
5. **Overclock e comportamento de tensão:** Evitar a fita dupla-face dos dissipadores baratos (difícil de remover depois) e usar pasta térmica nos dois lados dos chips. O kit Hynix A-die estabilizou em **7800 MT/s CL38** a **1.4 V** (respondendo melhor a 1.4 V do que a 1.45 V).

## Quando acionar na conversa
- Projetos ou reparos envolvendo módulos **DDR5** (troca de IC de memória, ressolda de PMIC/SPD hub, curto em trilho de alimentação no módulo).
- Conversão SODIMM → UDIMM ou reaproveitamento de memórias Hynix A-die para overclock.
- Dúvidas sobre quantidade de fluxo em *reballing* de BGAs pequenos sem máscara de alinhamento no PCB.

## Momentos-Chave (Timestamps)
- `[00:15](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=15s)` — Pré-aquecedor a 230 °C para vencer a solda *lead-free* (~220 °C) e remover os 8 ICs + chip SPD/BIOS.
- `[00:47](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=47s)` — Mistura com solda *leaded* e limpeza com malha dessoldadora para planificar os pads dos chips (Hynix 5600 / A-die).
- `[01:29](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=89s)` — Reballing no *jig* com estêncil: regra da camada fina de fluxo (nem demais, nem de menos).
- `[02:48](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=168s)` — Preparo do PCB AliExpress: estanhar com solda *leaded*, limpar eventual solda acidental nos contatos dourados e planificar com malha.
- `[03:33](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=213s)` — Transplante do chip SPD/BIOS original do SODIMM (e alternativa via placa ASUS Maximus por software).
- `[03:52](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=232s)` — Soldagem dos chips no PCB em pré-aquecedor (~200 °C) + ar quente (sem contorno serigrafado) e teste de retorno (*nudge*) com *dental pick*.
- `[04:40](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=280s)` — Medição obrigatória de resistência nos capacitores dos 3 *power rails* antes de testar na placa-mãe.
- `[05:39](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=339s)` — Montagem do dissipador com pasta térmica sem usar fita dupla-face; resultado final de **7800 MT/s CL38 a 1.4 V** (`[07:13](https://www.youtube.com/watch?v=bpT5CdOBNDU&t=433s)`).

## Adaptação para a Nossa Bancada
- **Ferramentas já disponíveis:** **MICROLONG 1080P** é essencial para alinhar estêncil e posicionar os 8 BGAs sem serigrafia no PCB; **Quicko T12-942** (ponta limpa + malha) prepara os pads e limpa eventuais respingos nos pinos dourados; **YiHUA 8858 IV** faz a soldagem final; multímetro padrão valida ausência de curto nos 3 rails de energia.
- **Limitações / Compras recomendadas (PENDENTES):** Exige **chapa pré-aquecedora** (200–230 °C) para sacar e soldar todos os BGAs uniformemente sem estressar o PCB fino do módulo, além de **jig + estêncil DDR5** (ver vídeo complementar `ddr5-laptop-to-desktop-conversion-yJNybrvVwss.md` com especificação de esferas 0.45 mm). Caso o SPD precise ser regravado externamente, avaliar gravador compatível.
