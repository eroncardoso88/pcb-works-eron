# Skill/Referência: This Red Devil RX 6700 XT Was the Repair From Hell — Soldering Up Challenge S1E6

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=g6538i1CD4E
- **Categorias / Tags:** GPU, AMD, RX 6700 XT, Red Devil, VRAM, GDDR6 Micron 2GB, AMD VRAM test, código 43, reballing VRAM, GPU-Z

## Por que esta referência é valiosa
- **Diagnóstico de VRAM em placas AMD (RDNA2):** Demonstra o fluxo completo na RX 6700 XT — medição de resistências e tensões (**12 V**, **0,75 V PEX**, **1,8 V**, **5 V**, **SOC**, **Memória ~100 Ω**, **VDDCI** e **GFX/Core** quase 0 Ω), seguida do uso do **AMD VRAM Test Tool** (do canal *DIY Repair Hour*), destacando que **os arquivos da RX 6800 funcionam na RX 6700 XT**. Se o teste demora muito para finalizar, já indica erro de memória.
- **Mapeamento físico e canal dual-channel:** Em AMD GDDR6 aqui testada, um canal (ex.: `F0` e `F1`) corresponde a **um único chip dual-channel** (Micron GDDR6 2 GB). A numeração na placa (`U20` a `U25` -> `A` a `F`) permite localizar rapidamente o módulo defeituoso. Além disso, o autor analisa a posição física: chip longe do slot PCIe (como o F) dificilmente sofre solda trincada por *sag*, apontando para morte do chip em si.
- **Alerta sobre compra de VRAM da China:** Chips anunciados como *"New 100% tested"* quase sempre são usados e repintados/remarcados para melhorar a leitura da serigrafia. Comprar a opção declarada como usada (*used*) costuma entregar o mesmo chip pagando menos.
- **Armadilha clássica de reparo AMD (Código 43 mesmo com teste de memória limpo):** Após trocar o chip F (que deu vídeo e depois morreu o chip E no FurMark -> tela verde), a troca do chip E deixou o teste de VRAM sem erros (mesmo aquecendo sem fan), mas a GPU travou em tela preta ao carregar driver e **Código 43 com configuração de memória ausente no GPU-Z** — sintoma típico de falha de memória/controlador, solda fria sob o core ou BIOS, ilustrando quando a relação custo/tempo torna o reballing do core AMD economicamente inviável.

## Quando acionar na conversa
- Reparo de **AMD RX 6000 (RX 6700 XT / RX 6800)** sem vídeo (*no POST*) com todas as tensões presentes.
- Dúvida sobre qual ferramenta usar em GPUs AMD para testar VRAM (equivalente ao MATS/MODS da NVIDIA) e como interpretar `F0`/`F1`.
- GPU apresenta **tela verde no FurMark**, **tela preta ao instalar driver AMD** ou **Código 43 com campos de memória vazios/desconhecidos no GPU-Z**, mesmo após o teste de VRAM passar.
- Decisão sobre compra de chips GDDR6 de reposição e troca de esferas *lead-free* por solda com chumbo antes da montagem.

## Momentos-Chave (Timestamps)
- [00:14](https://www.youtube.com/watch?v=g6538i1CD4E&t=14s) — Medição completa de resistências e tensões na RX 6700 XT (12 V, 0,75 V, 1,8 V, 5 V, SOC, Memória ~100 Ω, VDDCI, GFX).
- [01:15](https://www.youtube.com/watch?v=g6538i1CD4E&t=75s) — Uso do *AMD VRAM Test Tool* (arquivos da RX 6800) identificando falha no canal F (`F0`/`F1` = mesmo chip dual-channel Micron GDDR6 2 GB).
- [01:57](https://www.youtube.com/watch?v=g6538i1CD4E&t=117s) — Remoção da solda *lead-free* do chip de reposição e reballing com esferas com chumbo no gabarito para reduzir estresse térmico na placa.
- [02:42](https://www.youtube.com/watch?v=g6538i1CD4E&t=162s) — Mapeamento dos chips A–F (`U20`–`U25`) e avaliação de risco de trinca por empenamento (*sag*) conforme distância do slot PCIe.
- [03:42](https://www.youtube.com/watch?v=g6538i1CD4E&t=222s) — Dica de fornecedores: chips *"New 100% tested"* da China costumam ser usados e repintados.
- [04:55](https://www.youtube.com/watch?v=g6538i1CD4E&t=295s) — Falha em cascata: após reparar o canal F, o FurMark gera *Green Screen of Death* revelando morte do chip E.
- [06:13](https://www.youtube.com/watch?v=g6538i1CD4E&t=373s) — Após trocar o chip E: tela preta no driver, Código 43 e ausência de configuração de memória no GPU-Z (sinal de falha de memória/BIOS/core).
- [07:25](https://www.youtube.com/watch?v=g6538i1CD4E&t=445s) — Teste de VRAM sem falhas mesmo aquecendo sem ventoinha; análise de inviabilidade econômica de reballing do core vs. lucro.

## Adaptação para a Nossa Bancada
- **Diagnóstico Inicial e Software:** Multímetro e **Joyfox 30V/10A** validam todas as tensões/resistências citadas; o **AMD VRAM Test Tool** (assim como DDU e GPU-Z) pode ser baixado *on demand* no ambiente Linux/Windows da bancada.
- **Limitações para Retrabalho BGA (Sugestão de Compra):** Nossa bancada ainda **não possui**:
  1. **Pré-aquecedor BGA (chapa pré-aquecedora)** — indispensável para trocar módulos GDDR6 com segurança em PCBs grossos como o da Red Devil usando a **YiHUA 8858 IV**, evitando solda fria ou dano térmico em chips vizinhos.
  2. **Estênceis BGA GDDR6 (e para GPU core)** + esferas com chumbo e suporte/gabarito de reballing — necessários para replicar a troca das esferas *lead-free* por *leaded* vista em `01:57`.
