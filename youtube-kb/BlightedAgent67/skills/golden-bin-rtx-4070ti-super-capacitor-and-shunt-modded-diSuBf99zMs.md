# Skill/Referência: Golden Bin RTX 4070ti Super, Capacitor and Shunt Modded

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=diSuBf99zMs
- **Categorias / Tags:** GPU, RTX 4070 Ti Super, AD102, shunt mod, capacitor mod, MLCC, tântalo, undervolt, curva VF, GPU-Z, PerfCap Vrel, 12VHPWR

## Por que esta referência é valiosa
- **Shunt mod para contornar trava de power limit de BIOS:** Mesmo com a BIOS indicando 325 W, a placa limitava em 285 W após transplante de PCB. Soldar um resistor de **2 mΩ em paralelo** ao shunt existente engana o controlador para ler metade da corrente/potência real no 12VHPWR (seguro apenas quando o PCB/conector — aqui de RTX 4090 para >450 W — suporta com folga o consumo real de ~330–350 W).
- **MLCC vs. Tântalo no capacitor mod de VCore:** Ao ver `PerfCap Reason = Vrel` (limitação por regulação de tensão) no GPU-Z, o autor empilhou capacitores de tântalo e não teve ganho algum. Ele explica o motivo técnico: capacitores de **tântalo** fornecem capacitância de carga (*bulk capacitance*) para demandas instantâneas, algo que já sobra em um PCB de 4090 rodando um chip de menor consumo; para filtrar ruído de alta frequência e estabilizar tensão, deve-se usar **MLCCs** de múltiplos tamanhos físicos/capacitâncias em paralelo (cada tamanho filtra uma faixa de frequência diferente para o GND).
- **Atenção crítica à polaridade nos capacitores de VCore:** Ao soldar/empilhar capacitores atrás do núcleo, a polaridade dos pads inverte em certos trechos — uma ponte de solda coloca o trilho do núcleo diretamente em curto com o GND.
- **Diagnóstico visual de núcleo degradado via curva VF:** Os artefatos que surgem no Unigine Heaven ao baixar demais a tensão na curva VF (ex.: 3 GHz abaixo de 1,025 V) têm a mesma assinatura de um núcleo morto ou degradado em stock. Em GPUs com silício degradado dando artefato em stock, o paliativo/teste diagnóstico é fazer o inverso do undervolt: subir a tensão e reduzir o clock na curva VF.

## Quando acionar na conversa
- Discussão ou execução de **shunt mod** (cálculo de resistor em paralelo e segurança do conector 12VHPWR).
- Diagnóstico de **artefatos de GPU em stock** para diferenciar VRAM de núcleo degradado (teste subindo tensão/reduzindo clock na curva VF do Afterburner).
- Interpretação de `PerfCap Reason = Vrel` no GPU-Z e escolha correta entre capacitores de tântalo e MLCCs na filtragem de VCore.
- Dúvida sobre compatibilidade do núcleo **AD102** da RTX 4070 Ti Super vs. AD103 em PCBs de RTX 4090.

## Momentos-Chave (Timestamps)
- [00:16](https://www.youtube.com/watch?v=diSuBf99zMs&t=16s) — Compatibilidade de transplante: RTX 4070 Ti Super com núcleo **AD102** encaixa em PCB de RTX 4090 (a variante AD103 não é compatível).
- [00:52](https://www.youtube.com/watch?v=diSuBf99zMs&t=52s) — Execução do **shunt mod**: resistor de 2 mΩ em paralelo para dobrar o limite real quando a BIOS trava em 285 W.
- [03:46](https://www.youtube.com/watch?v=diSuBf99zMs&t=226s) — Análise de sensores no GPU-Z identificando `PerfCap = Vrel` (regulação de tensão).
- [04:16](https://www.youtube.com/watch?v=diSuBf99zMs&t=256s) — Empilhamento de capacitores, alerta de inversão de polaridade (risco de curto VCore-GND) e explicação técnica de MLCCs vs. tântalo.
- [06:33](https://www.youtube.com/watch?v=diSuBf99zMs&t=393s) — Ajuste de undervolt na curva VF do MSI Afterburner (estabilizado em 1,025 V @ 3 GHz) e demonstração de artefatos por sub-tensão / silício degradado.
- [07:42](https://www.youtube.com/watch?v=diSuBf99zMs&t=462s) — Relação quadrática da tensão na potência/calor da GPU e importância de testar estabilidade em cargas variadas (Heaven, Superposition e jogos).

## Adaptação para a Nossa Bancada
- **Soldagem de Shunts e MLCCs:** Totalmente executável com a **Quicko T12-942** e fluxo `AMTECH NC-559-ASM` (usando estanho com chumbo para facilitar a fusão sobre planos largos).
- **Prevenção de Curto:** Após qualquer intervenção nos capacitores de VCore ou shunts, inspecionar minuciosamente com o **MICROLONG 1080P** para garantir ausência de pontes entre pads de polaridade invertida e validar a resistência em Ohms no multímetro antes de conectar ao PC.
- **Testes de Carga e Curva VF:** Os testes com GPU-Z, MSI Afterburner, Unigine Heaven e Superposition rodam diretamente no **PC Windows** da bancada. Se for remover capacitores originais presos a planos térmicos grandes de VCore/GND sem estressar pads, a **YiHUA 8858 IV** pode precisar de auxílio de um **pré-aquecedor** (pendente na bancada).
