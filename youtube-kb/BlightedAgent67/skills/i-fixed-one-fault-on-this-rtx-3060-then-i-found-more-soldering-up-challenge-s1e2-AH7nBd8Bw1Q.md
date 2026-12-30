# Skill/Referência: I Fixed One Fault on This RTX 3060. Then I Found More — Soldering Up Challenge S1E2

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=AH7nBd8Bw1Q
- **Categorias / Tags:** GPU, RTX 3060 12GB, 1.8V, GS9216, PEX_RST, PCIe no detect, trilha rompida, oxidação, jumper, câmera térmica, limpeza

## Por que esta referência é valiosa
Demonstra um caso real de **múltiplas falhas simultâneas** numa RTX 3060 12GB e traz macetes práticos de bancada que evitam erros graves:
1. **Armadilha da câmera térmica:** tanto o buck `1.8V` (`GS9216`, muito comum nas linhas `1.8V` e `PEX` da série RTX 30) quanto um CI de LED RGB e seu resistor aqueciam; remover o resistor suspeito apagou tudo e fez o LED de entrada 12V piscar — provando que o defeito era no circuito do `GS9216`.
2. **Checagem obrigatória após trocar o buck `1.8V` (`GS9216`):** antes de energizar, **meça a resistência entre `1.8V` e `12V`** (além de cada trilha contra o GND). Um curto entre `12V` e `1.8V` mata o core instantaneamente.
3. **Protocolo completo para GPU com todas as tensões, mas "No Detect" no PCIe:**
   - Medir em **modo diodo** o primeiro par de dados PCIe (RX/TX, frente e verso do PCB), `REFCLK+`/`REFCLK-` na traseira e `PEX_RST`.
   - Com a placa energizada no PC, medir a saída da porta AND de **`PEX_RST`** (deve apresentar **`1.8V`**).
   - No caso do vídeo, um dos pads do 1º par de dados na traseira lia **`OL`** até o capacitor de acoplamento por causa de **oxidação verde ("green goblin goo") junto ao slot PCIe**.
4. **Limpeza de líquidos açucarados/orgânicos:** álcool isopropílico (IPA) não remove resíduo orgânico seco/grudento em portas HDMI/DP e PCB — **água e sabão** (seguido de secagem rigorosa) resolve muito melhor.
5. **Proteção de contatos e capacitores:** usar **fita Kapton** nos *gold fingers* PCIe ao fazer micro-jumpers perto do slot (pingar estanho no ouro exige rebanho), e usar pedaços de **lata de alumínio** como escudo térmico para capacitores eletrolíticos durante o uso de ar quente.

## Quando acionar na conversa
- GPU RTX série 30 (especialmente RTX 3060 12GB) com falta de `1.8V` ou `GS9216` aquecendo/instável.
- Placa com **todas as tensões presentes (`5V`, `1.8V`, `NVVDD`, `FBVDDQ`, `PEX`), mas não detectada no Windows/BIOS ("no detect")**.
- Suspeita de derramamento de líquido, resíduo verde esverdeado ("green goo") em conectores HDMI/DP ou trilhas corroídas próximas aos *gold fingers* PCIe.
- Dúvida de medições iniciais na RTX 3060 (Hynix `60 Ω`, `PEX` `13 Ω`).

## Momentos-Chave (Timestamps)
- [00:21](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=21s) — Medições iniciais na RTX 3060 12GB: `12V` (incluindo do slot), `5V`, `1.8V`, memória Hynix `60 Ω` e `PEX` `13 Ω`, mais inspeção do die.
- [01:00](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=60s) — Inspeção térmica: buck `1.8V` + bobina e controlador de LED/resistor aquecendo.
- [01:34](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=94s) — *Power sequence* da RTX 3060: `5V` -> `1.8V` -> Core -> Memória -> `PEX`.
- [01:56](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=116s) — Isolando suspeita no CI de LED e resistor quente (resistor aberto lê resistência altíssima ou `OL`).
- [03:30](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=210s) — Troca do buck `GS9216` usando escudo de lata de alumínio para proteger capacitores eletrolíticos.
- [04:10](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=250s) — **Teste crítico pós-solda:** medir `1.8V` contra `12V` (evitar curto catastrófico) e todas as trilhas contra GND antes de ligar.
- [05:10](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=310s) — Queda intermitente das tensões, reposição de resistor do *feedback* por boardview similar e reflow/retoque nos pinos do `GS9216`.
- [06:35](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=395s) — Checklist de diagnóstico de **"no detect"**: modo diodo no 1º par de dados PCIe, `REFCLK+`/`REFCLK-` e `PEX_RST`.
- [07:09](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=429s) — Medição ativa de `PEX_RST` na saída da porta AND (`1.8V`) e descoberta de linha aberta (`OL`) no 1º par de dados na traseira devido à oxidação perto do slot PCIe.
- [08:05](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=485s) — Reparo de trilhas PCIe com micro-jumper protegendo os contatos dourados com fita Kapton.
- [08:58](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=538s) — Remoção de resíduo orgânico/líquido seco em HDMI/DP usando água e sabão quando IPA não resolve.
- [09:42](https://www.youtube.com/watch?v=AH7nBd8Bw1Q&t=582s) — Teste inicial em riser PCIe x1 com Heaven Benchmark antes de montar o cooler completo e rodar FurMark/Superposition.

## Adaptação para a Nossa Bancada
- **Diagnóstico térmico e visual:** usar a **NOYAFA térmica** para flagrar o `GS9216` ou resistores aquecendo logo após energizar, e o **MICROLONG 1080P** para inspecionar minuciosamente a região logo acima dos *gold fingers* PCIe e dentro das portas HDMI/DP em busca de oxidação esverdeada antes mesmo de sair trocando CIs.
- **Solda e micro-jumper:** nosso estoque já conta com **fios de jumper esmaltados (0.01mm / 0.1mm)**, bisturi para raspar máscara, fluxo **AMTECH NC-559-ASM**, **Quicko T12-942** e **YiHUA 8858 IV** (usar vazão de ar baixa para não soprar o `GS9216` ou resistores vizinhos, erro que o próprio autor cometeu em `04:00`, e proteger capacitores com fita Kapton/alumínio). Lembrar de cobrir os pads reconstruídos com **máscara UV + lanterna UV**.
- **Insumos úteis:** conferir se há fita Kapton na bancada para proteger os *gold fingers* PCIe (caso não haja, incluir na lista de insumos).
- **Equipamentos extras:** não exige pré-aquecedor nem osciloscópio para este reparo (embora um testador PCIe dedicado agilize a checagem de pares de dados — se casos de "no detect" forem frequentes, vale avaliar um testador PCIe simples).
