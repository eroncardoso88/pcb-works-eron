# Skill/Referência: How to Stabilize a Degraded i9

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=fS2Sp-TMyZA
- **Categorias / Tags:** CPU, Intel Raptor Lake, i9-13900K, i9-14900K, Degradação, BIOS, Undervolt, Offset de Tensão, OCCT

## Por que esta referência é valiosa
Apresenta um método direto e reproduzível na BIOS para estabilizar processadores Intel Core i9 de 13ª e 14ª geração (Raptor Lake) já degradados — útil quando não há garantia/RMA disponível ou ao comprar CPUs com defeito barato. Explica que a degradação no silício é irreversível, mas o sintoma de crash/instabilidade é contornado travando o multiplicador *all-core* em uma frequência levemente menor (para fugir dos picos de 1,45V–1,5V+ da curva stock) e aplicando um pequeno offset de tensão positivo em passos de +5 mV até estabilizar no OCCT e na compilação de shaders.

## Quando acionar na conversa
- PC com Intel i9-13900K / 13900KS / 14900K apresentando telas azuis, erros de memória de vídeo na compilação de shaders ou falhas no OCCT.
- Ajuste fino de BIOS para reduzir tensão máxima sem perder desempenho relevante após degradação de silício.
- Avaliação de custo-benefício na compra de CPUs Intel 13ª/14ª geração usadas ou anunciadas como instáveis.

## Momentos-Chave (Timestamps)
- `[00:15](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=15s)` — Comportamento em 5,4 GHz P-core: VID em 1,45V ainda gera erro após ~40 minutos no OCCT.
- `[00:42](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=42s)` — Estratégia na BIOS: reduzir multiplicador para baixar a tensão exigida e ganhar margem térmica.
- `[01:16](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=76s)` — Aplicação de offset de tensão positivo em incrementos de +5 mV (+0,005V, +0,010V, +0,015V) até estabilizar.
- `[02:02](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=122s)` — Teste estável de 1h em 5,2 GHz P-core / 4,2 GHz E-core rodando a ~1,30V.
- `[02:21](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=141s)` — Ponto ideal ("sweet spot") atingido em 5,3 GHz P-core / 4,3 GHz E-core +5 mV rodando a ~1,35V (perda de 100 MHz, economia de 100 mV).
- `[02:57](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=177s)` — Ressalva importante: a degradação não tem cura, mas trava a progressão se mantiver tensões e temperaturas longe de 90–100°C.
- `[04:18](https://www.youtube.com/watch?v=fS2Sp-TMyZA&t=258s)` — Leitura da curva V/F na BIOS ASUS (evidência de degradação: tensão de 5,8 GHz só entrega 5,3 GHz estáveis) e dica contra 14900KS usados.

## Adaptação para a Nossa Bancada
- **Totalmente aplicável com a bancada atual:** Procedimento 100% em software/BIOS no **PC Windows** da bancada (OCCT para estresse de 1 hora + compilação de shaders em jogos + monitoramento de VCore/VID e temperatura). Não requer ferramentas extras de solda, osciloscópio ou gravadores.
