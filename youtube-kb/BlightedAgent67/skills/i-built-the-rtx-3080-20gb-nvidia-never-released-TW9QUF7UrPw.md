# Skill/Referência: I Built the RTX 3080 20GB Nvidia Never Released

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=TW9QUF7UrPw
- **Categorias / Tags:** GPU, RTX 3080 20GB, RTX 3090 PCB, GA102-200, clamshell, dual-rank, GDDR6X, reballing core, curto 1.8V-FBVDDQ, sense pins, MODS/MATS

## Por que esta referência é valiosa
Além de mostrar a engenharia por trás da montagem de uma **RTX 3080 20GB** (transplante de core `GA102-200` marcado `KD` — canal D desabilitado — para um PCB *clamshell/dual-rank* de **RTX 3090** com 20x chips GDDR6X de 1GB, 10 na frente e 10 atrás), o vídeo ensina **três técnicas avançadas de diagnóstico que valem ouro em qualquer reparo de GPU**:
1. **Truque para localizar curto ENTRE duas trilhas de alimentação (`1.8V` em curto com `FBVDDQ`):** injetar tensão na `1.8V` não gera calor se a corrente estiver vazando para a linha de memória (`FBVDDQ`) sem caminho para o terra! **Solução do autor:** faça um *jumper* temporário aterrando propositalmente a linha `FBVDDQ` ao GND e então injete tensão na `1.8V` — imediatamente o chip onde há ponte entre `1.8V` e `FBVDDQ` (`C1`) brilha na câmera térmica! (Lembrando de remover o jumper do GND depois).
2. **Sintoma clássico de PCB empenado / falha de *sense pins* sob o core:** numa placa EVGA empenada (*rocking*), os MOSFETs de `MSVDD` aqueciam e **zumbiam audivelmente como um mosquito** porque os pinos de *sense* de `MSVDD` e `NVVDD` sob o BGA do core não faziam contato.
3. **Armadilha do diagnóstico em placas *clamshell* (3090 / 3080 20GB):** o teste de memória (MODS/MATS) aponta o canal com erro (`C0`, `B1`), mas **não distingue se o defeito está no chip da frente ou no do verso** — às vezes é preciso testar/levantar ambos os chips do canal (e se um pad estiver sem comunicação com o core, exige reballing do próprio core).

## Quando acionar na conversa
- Curto **entre duas linhas de tensão** (ex: `1.8V` fechando curto com `FBVDDQ`/memória ou outra linha secundária) onde a injeção de tensão normal na fonte de bancada não consome corrente nem esquenta nada na câmera térmica.
- MOSFETs/DrMOS de `MSVDD` ou `NVVDD` **zumbindo audivelmente** após reballing de core ou em PCB empenado (suspeita de pinos *sense* desconectados).
- Diagnóstico de erros de memória em placas **clamshell / dual-rank** (RTX 3090, 3080 20GB, algumas 4060 Ti 16GB).
- Transplante de GPU/VRAM para PCB doador de RTX 3090 e gravação de BIOS modificada usando placa secundária.

## Momentos-Chave (Timestamps)
- [00:42](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=42s) — Alerta sobre PCB empenado (*rocking*) causando falha de contato nos pinos *sense* de `MSVDD`/`NVVDD` e **zumbido audível nos MOSFETs** sob energia.
- [02:42](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=162s) — Inspeção de PCB doador sem core/VRAM: injeção na linha de memória com câmera térmica revelando micro-bola de solda fechando curto.
- [03:43](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=223s) — Interpretação da marcação `KD` no core `GA102-200` (canal D desabilitado -> deixar os 2+2 pads do canal D vazios).
- [04:08](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=248s) — Teste de fusão BGA com *dental pick* (o core/chip "empurra de volta" pela tensão superficial quando todas as esferas fundiram).
- [04:25](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=265s) — **Macete genial:** como achar curto entre `1.8V` e `FBVDDQ` aterrando temporariamente a linha de memória (`FBVDDQ` -> GND) e injetando tensão na `1.8V` sob a câmera térmica.
- [05:51](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=351s) — Flash de BIOS modificada (20GB) usando vídeo integrado da placa-mãe e alternando a chave Dual-BIOS quando um chip de BIOS não aceita gravação.
- [06:21](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=381s) — Limitação do teste de memória em placas *clamshell*: erro em `C0` exigiu checar pads frente/verso e acabou sendo 1 pad sem comunicação com o core (reballing do core).
- [07:15](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=435s) — Comportamento raro: GDDR6X normalmente não dá vídeo quando falha, mas em `B1` gerou artefatos horizontais (chip frontal defeituoso).
- [09:33](https://www.youtube.com/watch?v=TW9QUF7UrPw&t=573s) — Validação final: GPU-Z (`x16`, `20 GB`), sensores individuais de VRAM no HWiNFO e atenção à curva de fan de BIOS de *blower* (50% até 100°C).

## Adaptação para a Nossa Bancada
- **Técnica de localização de curto entre trilhas (100% aplicável hoje):** caso encontremos duas trilhas em curto entre si (ex: `1.8V` <-> `FBVDDQ`), podemos usar exatamente o método do vídeo com nossa **Joyfox 30V/10A** (limitando tensão para `~1.0V–1.5V` e corrente controlada) + **NOYAFA térmica** após fazer o jumper temporário de uma das trilhas para o GND com a **Quicko T12-942**.
- **Limitação para reballing de core/20x GDDR6X:** transplante de core `GA102` e soldagem de 20 BGAs em PCB de 12+ camadas **não é viável apenas com a YiHUA 8858 IV** (risco altíssimo de empenar o PCB e perder *sense pins*, exatamente o pesadelo mostrado no início do vídeo). Para trabalhos desse nível, **esse é um bom momento para considerar comprar uma estação de pré-aquecimento BGA / máquina BGA e estênceis dedicados de core e GDDR6X**.
- **BIOS / Gravador (Pendente):** caso a GPU não dê vídeo nem permita flash via software como secundária, um gravador SPI externo (ex: **CH341A** com adaptador 1.8V ou **XGecu T48**) facilita muito a recuperação de BIOS.
