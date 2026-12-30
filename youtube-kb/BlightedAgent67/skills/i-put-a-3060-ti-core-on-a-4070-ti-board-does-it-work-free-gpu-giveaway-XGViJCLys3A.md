# Skill/Referência: I Put a 3060 Ti Core on a 4070 Ti Board. Does It Work? (Free GPU Giveaway)

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=XGViJCLys3A
- **Categorias / Tags:** GPU, RTX 3060 Ti, RTX 4070 Ti, Transplante de Núcleo, UP9628P, Straps de Memória, VBIOS, MATS/MODS, Shunt Mod

## Por que esta referência é valiosa
Ensina na prática como adaptar uma PCB da série 40 (placas de RTX 4070 Ti sem núcleo/VRAM vendidas barato) para receber um núcleo da série 30 (RTX 3060 Ti). O insight eletrônico central é a conversão de 1,2V para 1,8V no controlador `UP9628P` (o mesmo CI usado nas duas gerações, mudando apenas o resistor de feedback de 10 kΩ para 4,99 kΩ), além da verificação dos dois planos distintos de 1,8V e da reconfiguração dos resistores de *strap* de memória validada pelo arquivo `bios.log` do MATS/MODS. Também mostra que a compatibilidade de PCB depende do roteamento de memória e do mapeamento na VBIOS (3070 Ti falhou naquela PCB, enquanto 3060 Ti deu vídeo após escolher a VBIOS certa), e alerta sobre falhas em lotes de VRAM SK Hynix X005 em 3060 Ti.

## Quando acionar na conversa
- Projetos de transplante de núcleo RTX série 30 para PCBs doadoras série 40 ou alteração da tensão de saída do buck `UP9628P` (1,2V <-> 1,8V).
- Dúvidas sobre como funcionam os resistores de *memory strap* (GND = 0, 1.8V = 1) e como validar sua leitura via `bios.log` no MATS/MODS.
- Diagnóstico de erro em todos os chips de VRAM após transplante (incompatibilidade de roteamento PCB/VBIOS vs erro em canal específico por pad rompido no núcleo).
- Alerta sobre memórias SK Hynix X005 em RTX 3060 Ti e riscos de *shunt mod* em conectores 12VHPWR.

## Momentos-Chave (Timestamps)
- `[00:47](https://www.youtube.com/watch?v=XGViJCLys3A&t=47s)` — Diferença de alimentação: série 40 tem 1,2V (núcleo) e 1,8V separados para memória.
- `[01:12](https://www.youtube.com/watch?v=XGViJCLys3A&t=72s)` — Modificação no CI `UP9628P`: trocar resistor de feedback de 10 kΩ (série 40 -> 1,2V) por 4,99 kΩ (série 30 -> 1,8V).
- `[01:38](https://www.youtube.com/watch?v=XGViJCLys3A&t=98s)` — Checagem dos dois planos de 1,8V (não estão em curto entre si; diferença normal de ~42 mV: 1,831V vs 1,789V).
- `[02:01](https://www.youtube.com/watch?v=XGViJCLys3A&t=121s)` — Explicação dos resistores de *strap* (GND = 0, 1.8V = 1) para definir fabricante e densidade da VRAM (ex: 1 GB Micron GDDR6X).
- `[04:17](https://www.youtube.com/watch?v=XGViJCLys3A&t=257s)` — Uso do arquivo `bios.log` no MATS/MODS para confirmar se os *straps* estão sendo lidos corretamente apesar de erros em todos os chips.
- `[05:38](https://www.youtube.com/watch?v=XGViJCLys3A&t=338s)` — RTX 3060 Ti com memória SK Hynix X005 ruim exigindo troca de todos os chips de VRAM.
- `[06:13](https://www.youtube.com/watch?v=XGViJCLys3A&t=373s)` — Erro em canal específico (B1) apontando pad rompido / linha de comando aberta sob o núcleo.
- `[07:45](https://www.youtube.com/watch?v=XGViJCLys3A&t=465s)` — Shunt mod no 12VHPWR empilhando shunts de 2 mΩ (dobra a leitura de potência no GPU-Z).
- `[08:22](https://www.youtube.com/watch?v=XGViJCLys3A&t=502s)` — Lição principal: a VBIOS dita o mapeamento de memória entre o núcleo e os chips na PCB.

## Adaptação para a Nossa Bancada
- **Diagnóstico e Softwares:** A análise de *straps*, resistências e tensões nos dois planos de 1,8V pode ser feita com o multímetro padrão e a **Joyfox 30V/10A**; os testes **MATS/MODS** e leitura do `bios.log` rodam perfeitamente no PC **Linux** da bancada.
- **Soldagem de Straps/Feedback:** Resistores pequenos (feedback de 4,99 kΩ e straps) são facilmente trocados com a **Quicko T12-942** ou **YiHUA 8858 IV** + **MICROLONG 1080P**.
- **Equipamentos Pendentes:** O reballing e transplante de núcleo GPU + 8 chips de VRAM exigem **pré-aquecedor BGA e estênceis** (*pendentes*), e o flash externo de VBIOS (quando a placa não dá vídeo para flashear via sistema ou está corrompida) exige **gravador SPI/BIOS** (ex: CH341A com adaptador 1.8V ou XGecu T48, *pendentes*). *Esse é um bom momento para considerar comprar um gravador SPI/BIOS com adaptador 1.8V, pré-aquecedor BGA e estênceis para reparos avançados de GPU.*
