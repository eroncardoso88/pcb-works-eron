# Skill/Referência: I Sold This RTX 3080… It Came Back Dead — Soldering Up Challenge S1E4

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=kfUkQNH8r2s
- **Categorias / Tags:** GPU, RTX 3080, GA102, sem vídeo, no detect, fans 100%, PCIe, REFCLK, PERST, BGA empenado, VBIOS, modo diodo, NVFlashK, MATS/MODS, NVMT

## Por que esta referência é valiosa
- **Regra de ouro de triagem:** Se você comprou uma GPU vendida como "morta/com defeito" e ela funciona perfeitamente na bancada sem motivo aparente, **desconfie** — quase sempre há **solda fria BGA intermitente sob o núcleo** que voltará a falhar em dias/semanas; o reballing preventivo do core evita retorno/garantia.
- **Checklist sistemático para "No Detect + Fans a 100%" com tensões OK:**
  1. Confirmar 5 V, 1,8 V, MSVDD, NVVDD, Memória e PEX + térmica uniforme.
  2. Medir no conector **PCIe**: primeiro par de dados (`TX/RX`), **`REFCLK+` / `REFCLK-`** (2º e 3º pinos a partir do chanfro no verso), capacitores de acoplamento do primeiro par de dados no verso, continuidade entre os pinos PCIe e esses capacitores, e linha **`PEX_RESET` (`PERST#`)**. Qualquer abertura aqui causa *no detect*.
  3. Saber o que mora no **canto inferior esquerdo do núcleo (core)**: linhas do oscilador de clock, sinais **PWM das ventoinhas** (explicando fans em 100%!) e comunicação com o chip da **VBIOS**.
- **Diagnóstico de PCB empenado em "domo" (*dome shape*):**
  - Se o GPU-Z não lê a versão da BIOS ou o teste de memória dá erro imediato de VBIOS, verifique solda fria no canto do core ou meça os pads da **VBIOS (SOIC-8)** em modo diodo: 3 pinos vão para o core, 1 é GND, 2 são seletor de BIOS (em placa single-BIOS podem ler OL em uma polaridade — **inverta as pontas de prova** para confirmar) e 2 são 1,8 V.
  - Se após rebalar o core a placa passa a ter **MSVDD mas não sobe NVVDD (VCore)**, o PCB provavelmente está **abaulado no centro (formato de domo)**: o centro do chip encosta/esmaga e **fecha curto nas esferas centrais de VCore**, enquanto os cantos ficam abertos sem contato com a VBIOS. Tentar compensar com esferas de tamanhos diferentes é perda de tempo — a solução definitiva é **transplante de core + VRAMs para um PCB doador**.
- **Lições práticas:** (a) Em placas com **GDDR6X**, o relatório secundário **`NVMT`** pode acusar falha falsa mesmo com o **MODS** passando sem erros; (b) **Sempre energize na fonte de bancada logo após rebalar o core** para confirmar se NVVDD/VCore e todas as tensões sobem antes de montar no PC e depurar BIOS.

## Quando acionar na conversa
- GPU comprada "com defeito" que liga normal na bancada (alerta de falha intermitente de BGA).
- GPU **não detectada (*no detect*) com fans a 100%**, mesmo tendo todas as tensões (5 V, 1,8 V, PEX, MSVDD, NVVDD, Memória).
- GPU aparece no Gerenciador de Dispositivos, mas **GPU-Z não lê a versão da VBIOS** ou dá **erro imediato de VBIOS no MODS/MATS**.
- Pós-reballing de core em que **MSVDD sobe, mas VCore (NVVDD) fica zerado/em curto** por empenamento do PCB em formato de domo.

## Momentos-Chave (Timestamps)
- [00:32](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=32s) — Verificação de todas as tensões (5 V, 1,8 V, MSVDD, NVVDD, Memória, PEX), fases no osciloscópio e câmera térmica.
- [00:57](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=57s) — Checklist PCIe para *no detect*: primeiro par de dados, `REFCLK+/-` (2º e 3º pinos do chanfro no verso), capacitores de acoplamento, continuidade e `PEX_RESET`.
- [01:56](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=116s) — O que conecta no canto inferior esquerdo do core (clock do oscilador, PWM das fans e linhas da VBIOS).
- [02:15](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=135s) — Erro imediato de VBIOS no teste de memória + GPU-Z sem versão de BIOS revelando 2 esferas com solda fria sob o core.
- [03:30](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=210s) — Mapeamento em modo diodo dos 8 pads da VBIOS (incluindo dica de inverter pontas nos pinos seletores) e soldagem do SOIC-8 só com ferro de solda.
- [05:57](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=357s) — Armadilha do relatório secundário `NVMT` falhando em GDDR6X quando o MODS principal não acusa erros.
- [06:50](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=410s) — Descoberta de **PCB empenado em domo** (MSVDD OK, mas VCore em curto no centro do core e cantos abertos) → transplante para PCB doador.
- [08:32](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=512s) — Lição de fluxo: sempre testar todas as tensões na fonte de bancada imediatamente após rebalar o core.
- [09:34](https://www.youtube.com/watch?v=kfUkQNH8r2s&t=574s) — Regra de triagem: placa comprada "quebrada" que funciona de primeira precisa de reballing do core.

## Adaptação para a Nossa Bancada
- **Diagnóstico Elétrico e VBIOS:** O checklist PCIe (`TX/RX`, `REFCLK`, capacitores de acoplamento, `PERST#`), a medição em modo diodo dos 8 pads da VBIOS e a ressolda do chip SOIC-8 com a **Quicko T12-942** + fluxo `AMTECH NC-559-ASM` + malha dessoldadora são 100% compatíveis com a bancada atual.
- **Inspeção e Fonte:** O **MICROLONG 1080P** ajuda a achar capacitores PCIe trincados/arrancados e conferir as pernas do SOIC-8; a **Joyfox 30V/10A** + **NOYAFA térmica** validam imediatamente após qualquer retrabalho se NVVDD/VCore sobe sem curto. O **MODS/MATS** pode ser rodado via pendrive Linux na bancada.
- **Equipamentos Pendentes (Sugestão de Compra):** Para rebalar um core grande de **RTX 3080 (GA102)** ou transplantar para PCB doador sem empenar a placa (evitando justamente o problema de *dome shape*!), é fortemente recomendável adquirir **pré-aquecedor BGA** e **estêncil GA102/GDDR6X**. Também vale sinalizar **osciloscópio** (para validar chaveamento de fases/clock de cristal) e gravador **CH341A / T48 com adaptador 1,8 V** para regravar VBIOS na bancada.
