# Skill/Referência: I Transplanted a 4070 Ti Super Core Into an ASUS Strix 4090 — Soldering Up Challenge S1E5

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=16bB95Bb4LI
- **Categorias / Tags:** GPU, RTX 4070 Ti Super, RTX 4090, AD102, transplante de PCB, reballing, erro F0, NVFlashK, Dual BIOS, power saving, thermal pads, hotspot

## Por que esta referência é valiosa
- **Regra empírica do erro `F0` em placas RTX:** Quando o teste de memória acusa falha em **F0** (último chip de memória, posicionado no canto inferior esquerdo do núcleo próximo ao slot PCIe), o defeito normalmente está em solda fria/trincada sob o **núcleo (core)** — exigindo **reballing do core**, e não troca do módulo de VRAM.
- **Compatibilidade AD102 (4070 Ti Super → PCB de 4090):** Modelos da RTX 4070 Ti Super baseados no die **AD102** podem ser transplantados integralmente (core + 8 VRAMs) para um PCB doador de **RTX 4090** (os 4 bancos adicionais de memória ficam vazios, pois o barramento extra é bloqueado por *fuse* no silício).
- **Armadilha de "Power Saving" na ASUS Strix 4090 (e 3080/3090 Strix):** Ao energizar a placa na bancada (e até no Windows sem carga pesada), **apenas 2 fases do topo esquerdo e 1 fase de memória acendem na câmera térmica** (e ficam sem chaveamento aparente no restante no osciloscópio). Isso é comportamento normal de economia de energia gerenciado pelo firmware do controlador PWM — **não tente trocar o controlador PWM** sem motivo, até porque controladores modernos possuem **firmware gravado internamente** e não funcionam sem programação prévia.
- **Flash pós-transplante com NVFlashK + Dual BIOS:** Com a BIOS original de 4090 no PCB doador, a placa não dá vídeo e o teste de memória falha. É necessário bootar com GPU primária, usar o **NVFlashK** (ignora *board mismatch*) para gravar a BIOS da 4070 Ti Super e lembrar de virar a chave física de **Dual BIOS** para gravar ambos os chips.
- **Diagnóstico térmico imediato de thermal pad grosso demais:** No FurMark, se o **Hotspot da GPU dispara (+20 °C de delta)** enquanto a **VRAM fica anormalmente fria (ex.: 32 °C)**, os thermal pads da memória estão espessos demais (aqui 0,5 + 1 mm = 1,5 mm sobre onde pedia ~1,2/1,25 mm), impedindo o contato correto do dissipador com o die.

## Quando acionar na conversa
- Erro de memória no canal **F0** em placas RTX 30/40 (decisão entre mexer na VRAM vs. rebalar o core).
- Análise de câmera térmica em **ASUS Strix 3080/3090/4090** onde apenas 2 fases de VCore + 1 de memória esquentam em repouso (suspeita falsa de controlador PWM morto).
- Transplante de núcleo **AD102** entre placas, troca de BIOS com **NVFlashK** por *ID mismatch*, ou substituição de controlador PWM com firmware interno.
- Problema pós-montagem com **Hotspot muito alto (+20 °C delta) e memória fria (~32 °C)** após troca de thermal pads.

## Momentos-Chave (Timestamps)
- [00:15](https://www.youtube.com/watch?v=16bB95Bb4LI&t=15s) — Checagem de trilhos na 4070 Ti Super: 12 V, 12 V slot, 5 V, 3,3 V, 1,2 V, PEX, memória e 1,8 V na BIOS.
- [00:59](https://www.youtube.com/watch?v=16bB95Bb4LI&t=59s) — Regra do **erro F0** (canto inferior esquerdo) apontando para reballing do núcleo AD102 e decisão de transplante para PCB Strix 4090.
- [01:48](https://www.youtube.com/watch?v=16bB95Bb4LI&t=108s) — Explicação dos 4 pads de VRAM vazios no PCB 4090 (*fused off* no silício AD102 da 4070 Ti Super).
- [02:45](https://www.youtube.com/watch?v=16bB95Bb4LI&t=165s) — Técnica de soldagem BGA com ar quente e leve toque (*nudge*) confirmando retorno elástico pela tensão superficial.
- [03:13](https://www.youtube.com/watch?v=16bB95Bb4LI&t=193s) — Comportamento de **Power Saving** na câmera térmica (apenas 2 fases no topo esquerdo + 1 fase de memória ativas; detalhado em `04:20`–`05:25`).
- [03:35](https://www.youtube.com/watch?v=16bB95Bb4LI&t=215s) — Gravação da BIOS via **NVFlashK** (contornando *mismatch*) nos dois chips através da chave **Dual BIOS**.
- [05:01](https://www.youtube.com/watch?v=16bB95Bb4LI&t=301s) — Alerta crítico: controladores PWM modernos têm firmware interno e não podem ser trocados por um chip aleatório sem o firmware.
- [06:21](https://www.youtube.com/watch?v=16bB95Bb4LI&t=381s) — Sintoma clássico de thermal pad espesso demais: delta de 20 °C no hotspot do núcleo com VRAM a apenas 32 °C.

## Adaptação para a Nossa Bancada
- **Validação Elétrica e Térmica:** A **Joyfox 30V/10A** confere todos os trilhos do PCB doador antes e depois da soldagem BGA, e a câmera **NOYAFA** permite observar o padrão normal de 2 fases + 1 de memória (*power saving*) sem cair na armadilha de condenar o PWM.
- **Software de Flash e Testes:** O **NVFlashK**, GPU-Z, Heaven, Superposition e FurMark rodam normalmente no **PC Windows** da bancada (usando vídeo integrado ou GPU primária para dar boot).
- **Equipamentos Pendentes (Sugestão de Compra):** Um transplante de núcleo **AD102** + 8 módulos GDDR6X **não deve ser tentado** apenas com a **YiHUA 8858 IV** — é indispensável comprar **chapa pré-aquecedora BGA** de grande porte e **estênceis BGA dedicados (AD102 + GDDR6X)** para evitar empenamento do PCB e solda fria. Um gravador **CH341A / T48 (com adaptador 1,8 V)** também ajuda caso seja necessário regravar a BIOS externamente.
