# Skill/Referência: DDR5 Sodimm Adapters Vs Full Soldered Conversion, MAX OC

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=MTYtqKFpveQ
- **Categorias / Tags:** Memória RAM, DDR5, SODIMM, UDIMM, BGA, Reballing, Hynix A-die, Overclock

## Por que esta referência é valiosa
Compara na prática o teto de frequência e latência entre usar adaptadores baratos de SODIMM para desktop (~US$ 7) versus realizar a conversão BGA completa transferindo os chips DDR5 (Hynix A-die) e o CI SPD/BIOS do pente de notebook para uma PCB UDIMM de desktop. Mostra dados reais: os adaptadores limitam o clock a 6000 MT/s (embora permitam timings bem apertados como CL28, úteis em sistemas AMD X3D), enquanto a conversão BGA soldada direta libera até 8000 MT/s CL40 estáveis. Também documenta o passo a passo da conversão BGA (remoção a ~240°C no pré-aquecedor, reballing com esferas com chumbo 0,45 mm para reduzir estresse térmico, aplanamento de pads sem marcação para alinhamento visual e transplante do chip SPD).

## Quando acionar na conversa
- Avaliação de uso de memórias DDR5 SODIMM de notebook em desktops (adaptador passivo vs transplante BGA para PCB UDIMM).
- Passo a passo de reballing e soldagem BGA de módulos de memória DDR5 (diâmetro de esfera, temperatura, transferência do CI SPD/BIOS).
- Referência de tensões iniciais de overclock DDR5 (SA, VDD/VDDQ, TX/IMC).

## Momentos-Chave (Timestamps)
- `[00:24](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=24s)` — Hardware do teste: Kingston SODIMM 16 GB Hynix A-die 5600, adaptador AliExpress de US$ 7, Z790 Apex Encore (2 DIMMs) e i9-13900KS.
- `[01:46](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=106s)` — Tensões iniciais de referência para DDR5: SA 1,2V, VDD/VDDQ 1,4V, transmissor/controlador 1,3V (com ventoinha dedicada).
- `[03:03](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=183s)` — Teto com adaptadores SODIMM: não passa de 6000 MT/s, mas estabiliza em CL28 (bom para AMD X3D).
- `[04:10](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=250s)` — Início da conversão BGA: fluxo sob os chips e pré-aquecedor até ~240°C (fusão lead-free entre 210–230°C).
- `[04:34](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=274s)` — Reballing individual com gabarito e esferas com chumbo de 0,45 mm (~1 min/chip + 30s reflow) para submeter os chips a menos calor.
- `[05:20](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=320s)` — Transplante obrigatório do chip SPD/BIOS do SODIMM para a PCB UDIMM + alinhamento visual sobre pads planos e toque leve com palito de dente no reflow.
- `[06:35](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=395s)` — Tensões para alta frequência na PCB convertida: VDD/VDDQ 1,45V (modo alta tensão), SA 1,25V, MC 1,25V.
- `[07:14](https://www.youtube.com/watch?v=MTYtqKFpveQ&t=434s)` — Resultado da conversão completa: 8000 MT/s CL40 estáveis por 1h30.

## Adaptação para a Nossa Bancada
- **Adaptação sem BGA:** A opção com adaptador SODIMM (até 6000 MT/s CL28) não exige retrabalho algum e pode ser testada diretamente em bancada.
- **Conversão BGA completa:** O transplante do chip SPD/BIOS (SOIC/QFN pequeno) é tranquilo com a **YiHUA 8858 IV** e a **Quicko T12-942**, e a conferência de alinhamento/curtos é feita com **MICROLONG 1080P** e multímetro. Contudo, dessoldar e rebalar todos os ICs DDR5 exige **pré-aquecedor (até ~240°C)** e **gabarito/estêncil DDR5 para esferas de 0,45 mm** (*pendentes na bancada*). *Esse é um bom momento para considerar comprar um pré-aquecedor e um kit de estênceis DDR4/DDR5 com esferas 0.45 mm com chumbo se houver demanda de conversão ou reparo de módulos de RAM.*
