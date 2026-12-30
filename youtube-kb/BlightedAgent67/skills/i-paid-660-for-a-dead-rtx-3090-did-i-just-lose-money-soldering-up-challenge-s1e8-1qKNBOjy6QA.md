# Skill/Referência: I Paid $660 for a Dead RTX 3090. Did I Just Lose Money? — Soldering Up Challenge S1E8

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=1qKNBOjy6QA
- **Categorias / Tags:** GPU, RTX 3090, ASUS Strix, Resistor Shunt, Curto 12V, MOSFET, Injeção de Tensão, PTM7950, VRM

## Por que esta referência é valiosa
Documenta uma armadilha clássica em GPUs de alto consumo "não detectadas": o conector de 8 pinos lê resistência normal (sem curto aparente) e 5V/1.8V sobem, mas NVVDD, MSVDD, PEX e VRAM não sobem porque os **resistores shunt de 5 mΩ na linha de 12V explodiram em aberto**, funcionando como fusíveis e escondendo um curto direto para o GND no lado pós-shunt (DrMOS em curto). Traz uma técnica de ouro para segurança: antes de injetar tensão para achar o MOSFET queimado na câmera térmica, **fechar curto proposital do MSVDD (ou NVVDD) para o GND com um fio** impede que os 12V vazem através do MOSFET defeituoso e matem o núcleo/VRAM. Também destaca peculiaridades das ASUS Strix 3080/3090 (economia de fases em repouso enganando testes de PWM fora do PC e bug de LEDs piscando nos conectores de 8 pinos) e o uso de folha PTM em GPUs acima de 375W TDP.

## Quando acionar na conversa
- RTX 3080/3090 com 5V e 1.8V presentes, sem curto nos conectores de 8 pinos, mas sem VCore/MSVDD/VRAM/PEX e VRMs frios.
- Diagnóstico de resistores shunt abertos ou chamuscados na linha de 12V (sempre trocar o shunt parcialmente queimado, pois seu valor ôhmico pode ter alterado e corromper a telemetria de potência).
- Injeção de tensão segura em curto de 12V no VRM (como proteger o núcleo de vazamento pelo high-side MOSFET).
- Dúvidas sobre fases desligadas em repouso ou LEDs de energia piscando na ASUS Strix 3080/3090, e prevenção de pump-out com PTM7950.

## Momentos-Chave (Timestamps)
- `[00:16](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=16s)` — Medições iniciais normais (1,8V, memória e PEX sem curto; 12V e 5V ok).
- `[01:04](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=64s)` — Placa energizada tem 5V e 1,8V, mas faltam NVVDD, MSVDD, PEX e memória; VRMs frios na térmica.
- `[01:32](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=92s)` — Descoberta visual: dois resistores shunt (5 mΩ) na linha de 12V explodiram/abriram como fusíveis.
- `[02:48](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=168s)` — Medição nos dois lados do shunt explodido: lado da fonte sem curto, lado do VRM em curto direto com o terra.
- `[03:14](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=194s)` — Fechando o shunt aberto com gota de solda para permitir injeção de tensão pelo conector de 8 pinos.
- `[03:29](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=209s)` — **Macete de proteção:** aterrar o rail MSVDD com um fio durante a injeção de tensão evita vazamento para o núcleo e destaca o MOSFET em curto na térmica.
- `[04:35](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=275s)` — Troca obrigatória também do shunt apenas chamuscado (valor alterado estraga o monitoramento de potência) e reposição com shunt de 5 mΩ.
- `[05:31](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=331s)` — Checagem de PWM no osciloscópio: duas fases inferiores não chaveiam na bancada devido ao recurso de economia de energia da ASUS Strix (exige teste no PC).
- `[06:24](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=384s)` — Aplicação de folha PTM recortada usando um núcleo queimado como gabarito em placas acima de 375W TDP (evita pump-out).
- `[07:23](https://www.youtube.com/watch?v=1qKNBOjy6QA&t=443s)` — Bug conhecido de firmware nas ASUS Strix 3080/3090: LEDs dos conectores de 8 pinos piscam em idle mesmo com leitura de potência normal.

## Adaptação para a Nossa Bancada
- **Diagnóstico e Segurança:** O aterramento de proteção no MSVDD/NVVDD + injeção com corrente controlada na **Joyfox 30V/10A** + localização do DrMOS/MOSFET em curto com a **NOYAFA térmica** funcionam perfeitamente na nossa bancada. Inspeção visual dos shunts e pinos com **MICROLONG 1080P**.
- **Soldagem de MOSFETs/Shunts:** A **Quicko T12-942** troca os shunts facilmente, mas um DrMOS/MOSFET de potência soldado ao plano de terra de uma RTX 3090 tem altíssima dissipação térmica: a **YiHUA 8858 IV** sozinha pode sofrer para soltar sem estressar a placa. *Esse é um bom momento para considerar comprar um pré-aquecedor de PCB para auxiliar na troca de DrMOS em GPUs de 350W+.*
- **Medição de PWM das Fases:** Não possuímos **osciloscópio** ainda (*pendente na bancada*) para conferir o chaveamento PWM de cada fase antes de plugar no PC. *Esse é um bom momento para considerar comprar um osciloscópio (ex: modelos digitais de entrada/portáteis USB ou bancada 50–100 MHz) para validar sinais PWM de VRM com segurança antes de instalar a GPU no slot PCIe.*
