# Skill/Referência: Revisiting The First GPU I Ever Repaired

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=fE_dKSCYt3I
- **Categorias / Tags:** GPU, RTX 3080, RTX 3090, RTX 3060 Ti, Thermal Throttling, Hotspot, Trilha Rompida, Resistor 0 Ohm, Ventoinhas

## Por que esta referência é valiosa
Apresenta métricas e armadilhas essenciais para diagnóstico de GPUs Nvidia: um delta superior a 15°C entre a média do núcleo e o sensor de Hotspot indica falha na pasta térmica (vazamento/pump-out), podendo mascarar temperaturas reais ainda maiores e causar travamentos em jogos. Mostra também uma falha recorrente em RTX 3080/3090 (resistor de 0 ohm aberto na linha de 12V para o conversor buck do PCIe, impedindo a detecção da placa) e como reconstruir corretamente a alimentação de 12V corroída das ventoinhas usando um boardview similar para puxar um jumper direto do conector de 8 pinos, em vez de gambiarras externas. Alerta ainda contra o erro fatal de encostar a ponteira do multímetro fechando curto entre 12V e 1,8V com a placa energizada.

## Quando acionar na conversa
- GPU apresentando crashes em jogos leves/pesados com delta > 15°C entre GPU Core e Hotspot (ou VRAM a 110°C).
- RTX 3080/3090 não detectada por falta de alimentação no buck PCIe (resistor 0 ohm aberto).
- Ventoinhas da GPU não giram e a medição no pino de 12V do conector mostra tensão flutuante (5V–6V) que zera ao plugar a fan.
- Cuidados para iniciantes ao medir placas energizadas e ao comprar lotes de placas de mineração oxidadas.

## Momentos-Chave (Timestamps)
- `[00:27](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=27s)` — GPU com delta de 20°C no núcleo e VRAM a 110°C no FurMark causando thermal throttling.
- `[00:53](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=53s)` — Regra prática em Nvidia: delta > 15°C entre núcleo e hotspot indica pasta térmica comprometida/pump-out.
- `[01:40](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=100s)` — Dificuldade de soldar capacitores com solda sem chumbo apenas com ferro de solda em PCB de GPU; capacitores de filtragem 12V não impedem funcionamento.
- `[01:57](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=117s)` — Falha clássica em 3080/3090: resistor de 0 ohm que leva 12V ao conversor buck PCIe aberto (impede detecção da placa).
- `[02:58](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=178s)` — Uso de boardview similar para rastrear os 12V das fans (indutor -> shunt -> conector 8 pinos).
- `[03:27](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=207s)` — Sintoma de trilha corroída sob carga: lê 6V/5V oscilando em vazio e cai para 0V ao conectar as fans; solução com jumper até o conector de 8 pinos.
- `[05:38](https://www.youtube.com/watch?v=fE_dKSCYt3I&t=338s)` — Alerta crítico: encostar ponteira do multímetro entre capacitor de 12V e 1,8V queima o núcleo; cuidado com risers inseridos ao contrário e placas de mineração corroídas.

## Adaptação para a Nossa Bancada
- **Totalmente aplicável com a bancada atual:** Diagnóstico completo possível com o multímetro padrão, inspeção de corrosão no **MICROLONG 1080P** e consulta a boardviews gratuitos no **OpenBoardView** (Linux/Windows/Mac).
- **Reparo:** Use fio de jumper esmaltado (0.1mm ou mais grosso para corrente de fans, ou fio AWG fino isolado se puxar do 8 pinos para o conector de fan) com a **Quicko T12-942**, fluxo `AMTECH NC-559-ASM` e máscara UV para fixar. Para melhorar a transferência térmica em GPUs de alta dissipação, pré-aqueça levemente a área com a **YiHUA 8858 IV** ao soldar em planos de terra/12V grandes.
- **Segurança:** Sempre isole capacitores vizinhos ou use ponteira bem fina ao medir tensões próximas a linhas de 12V e 1,8V com a **Joyfox 30V/10A** ligada.
