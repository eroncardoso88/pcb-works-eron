# Skill/Referência: I Doubled The RTX 3070’s VRAM (8GB → 16GB)

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=k_V5aoUO9EI
- **Categorias / Tags:** GPU, RTX 3070, VRAM mod, 8GB para 16GB, BGA, GDDR6, Samsung, strap resistors, MATS/MODS, Prefer Maximum Performance, pré-aquecedor

## Por que esta referência é valiosa
Guia prático completo de upgrade de VRAM em **RTX 3070 (8GB -> 16GB)** usando 8x chips **Samsung GDDR6 de 2GB**, revelando três segredos cruciais que não são óbvios:
1. **Regra de compatibilidade de BIOS:** upgrades de VRAM só funcionam se a BIOS já contiver os *timings* dos novos chips (motivo pelo qual 3070 8GB->16GB funciona e 3090 24GB->48GB não dá boot). Em GDDR6 só existem módulos de 1GB e 2GB, logo só é possível dobrar de 8GB para 16GB.
2. **Workaround obrigatório contra tela preta (específico do mod na RTX 3070):** mesmo com os *timings* na BIOS, a RTX 3070 modificada para 16GB **dá tela preta ao baixar os clocks (downclock)** após subir o driver! É obrigatório dar boot pelo vídeo integrado da placa-mãe e configurar no **Painel de Controle da Nvidia -> Gerenciar as configurações em 3D -> Modo de gerenciamento de energia = "Preferência por desempenho máximo"** (*Prefer maximum performance*).
3. **Configuração binária exata dos Strap Resistors (Samsung 1GB -> 2GB):**
   - Samsung 1GB = **Strap 0 (`000`)**: `STRAP2=0`, `STRAP1=0`, `STRAP0=0` (todos em *pull-down* para GND).
   - Samsung 2GB = **Strap 6 (`110` em binário = 4+2+0)**: mover os resistores de **`STRAP2`** e **`STRAP1`** de *pull-down* (GND) para *pull-up* (`1.8V`), mantendo `STRAP0` em `0` (GND).

## Quando acionar na conversa
- Projetos de upgrade de VRAM em GPUs GDDR6 (especialmente RTX 3070 8GB -> 16GB com chips Samsung).
- Dúvida sobre codificação binária de *strap resistors* (pull-up `1.8V` vs pull-down `GND`) em GPUs Nvidia RTX série 30.
- GPU com VRAM trocada/ampliada que apresenta tela preta ao subir driver ou ao oscilar clock (*downclock*).
- Remoção limpa de *thermal pad* de mudança de fase (PTM) endurecido sobre o die (aquecer a placa antes facilita muito a limpeza).

## Momentos-Chave (Timestamps)
- [00:52](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=52s) — Macete: pré-aquecer a placa torna a remoção da folha PTM (mudança de fase) no die muito mais fácil.
- [01:10](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=70s) — Limites de módulos GDDR6 (1GB/2GB) vs GDDR7 (2GB/3GB) e por que a compatibilidade da BIOS define se o mod é viável.
- [02:24](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=144s) — Aviso sobre instabilidade no *downclock* da RTX 3070 16GB (exige ajuste no Painel da Nvidia).
- [02:50](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=170s) — Técnica BGA com pré-aquecedor, ar quente e sonda (*dental pick*) tocando cada chip para confirmar fusão completa das esferas.
- [03:03](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=183s) — Medição pós-solda de `1.8V` e `FBVDDQ` (memória) antes de energizar para detectar curtos por baixo das BGAs.
- [03:22](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=202s) — Teste de memória (MODS/MATS) acusando erro no canal **`D1`** (reflow resolveu) e mostrando o valor atual dos *straps*.
- [03:36](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=216s) — Explicação detalhada da lógica binária dos *straps*: mudar de `000` (Samsung 1GB) para `110` / Strap `6` (Samsung 2GB) puxando `STRAP2` e `STRAP1` para `1.8V`.
- [04:55](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=295s) — Boot inicial pelo vídeo integrado da placa-mãe para configurar **Prefer maximum performance** no Painel de Controle Nvidia antes de ligar o monitor na GPU.
- [05:24](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=324s) — Validação final dos *straps* (`6`) e reconhecimento de `16 GB` Samsung no GPU-Z.
- [06:17](https://www.youtube.com/watch?v=k_V5aoUO9EI&t=377s) — Resultado prático de benchmark: Superposition 4K caiu ~200 pts por consumo extra dos 16GB batendo no *Power Limit*; ganho real aparece quando o jogo/IA excede 8GB.

## Adaptação para a Nossa Bancada
- **Pré-aquecedor (Pendente — Crítico):** remover e soldar **8 chips BGA de GDDR6** em um PCB multicamadas de RTX 3070 **sem chapa pré-aquecedora** apenas com a **YiHUA 8858 IV** gera altíssimo risco de empenar a placa, arrancar pads ou deixar solda fria (como já ocorreu no canal `D1` mesmo com pré-aquecedor). **Esse é um bom momento para considerar comprar um pré-aquecedor BGA (chapa aquecedora controlada)** antes de tentar mods completos de 8x VRAMs.
- **Reballing & Softwares:** se os chips de 2GB forem usados/recuperados, será necessário **estêncil GDDR6 + jig de reballing + esferas/pasta** (pendentes na bancada). O diagnóstico por canal (`D1`) usa **MODS/MATS** (podemos baixar *on demand* no ambiente Linux da bancada) e o multímetro padrão confere os `1.8V` / `GND` dos *straps*.
- **Inspeção:** **MICROLONG 1080P** para alinhamento dos *straps* 0402/0201 e conferência visual das bordas das VRAMs.
