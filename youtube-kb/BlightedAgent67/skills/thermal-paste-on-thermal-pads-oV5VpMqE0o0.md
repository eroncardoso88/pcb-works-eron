# Skill/Referência: Thermal Paste on Thermal Pads?!?!?!

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=oV5VpMqE0o0
- **Categorias / Tags:** GPU, RTX 3080, GDDR6X, Térmica, Thermal Pad, Pasta Térmica, FurMark, HWiNFO

## Por que esta referência é valiosa
Teste empírico em uma RTX 3080 rodando FurMark a **450 W** (ventoinhas a 100%) com monitoramento por chip no **HWiNFO**, desmistificando o uso de pasta térmica sobre *thermal pads* antigos e mostrando o impacto real da temperatura do core sobre a VRAM:
1. **O core aquece a memória através do PCB:** Quanto mais frio o core estiver, mais fria a memória ficará, porque grande parte do calor que chega à GDDR6X vem pela própria placa. Ao misturar **GD900 + MX-4** no core, a pasta perdeu eficiência, o core disparou e puxou a temperatura da memória para cima *mesmo com thermal pads novos* (Gelid Ultimate/Extreme).
2. **Pasta sobre thermal pads antigos funciona (com ressalvas):** Antes da intervenção, a memória bateu 96 °C rapidamente (teste abortado). Aplicando uma pequena gota de pasta barata (**HY510**) sobre cada um dos 12 módulos de memória em contato com os pads antigos, as memórias estabilizaram em **80–82 °C** por 10 minutos a 450 W.
3. **Comparativo de pastas no core:** HY510 não serve para o core de 450 W; GD900 foi muito superior à MX-4 (e à mistura das duas); **GD2** pura entregou **delta de apenas 7 °C no core** e memórias entre **74–76 °C** (com pads trocados e pads dobrados no *backplate* cobrindo inclusive o *memory driver* traseiro sem refrigeração de fábrica).
4. **Custo-benefício vs. limpeza:** Passar pasta nos pads antigos melhora o contato térmico e economiza na compra de pads novos, mas faz bastante sujeira e não iguala o desempenho de pads novos de boa qualidade + pasta de alta condutividade no core.

## Quando acionar na conversa
- GPUs RTX 3080 / 3080 Ti / 3090 com GDDR6X batendo >90–100 °C e sofrendo *thermal throttling* mesmo após troca de *thermal pads*.
- Casos de manutenção preventiva econômica onde os pads originais ainda têm espessura/elasticidade razoável, mas contato ruim.
- Quando a temperatura da VRAM continua alta após trocar pads — verificar primeiro se o **core** (delta/hotspot) está mal montado ou com pasta inadequada/misturada.

## Momentos-Chave (Timestamps)
- `[00:21](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=21s)` — Falha da pasta barata HY510 no core e resultado inicial com GD900 a 450 W no FurMark (memória subindo rápido para 96 °C).
- `[01:21](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=81s)` — Aplicação de pequenas gotas de pasta térmica HY510 sobre os 12 chips de memória contra os pads antigos.
- `[01:41](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=101s)` — Insight térmico: manter o core frio reduz a temperatura da memória, pois o PCB transfere calor do core para a VRAM.
- `[01:54](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=114s)` — Resultado no FurMark (10 min a 450 W): memória cai para 80–82 °C por chip no HWiNFO, com boa marca de contato circular.
- `[02:46](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=166s)` — Erro controlado: mistura de GD900 com MX-4 no core + reutilização de pads dobrados no *backplate* (incluindo *memory driver* traseiro).
- `[03:19](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=199s)` — Prova de que a mistura GD900+MX-4 piorou o core e elevou a memória mesmo com pads novos (Gelid).
- `[03:51](https://www.youtube.com/watch?v=oV5VpMqE0o0&t=231s)` — Teste final com GD2 pura no core + pads novos: delta de 7 °C no core e VRAM em 74–76 °C.

## Adaptação para a Nossa Bancada
- **100% executável com a bancada atual:** Não exige nenhuma ferramenta pendente.
- **Validação térmica:** Além de rodar **FurMark** e **HWiNFO** no **PC Windows**, podemos usar a câmera térmica **NOYAFA** para localizar se o *backplate* está realmente absorvendo calor (ponto frio no backplate = falta de contato de pad traseiro) e identificar *drivers* de memória ou fases de VRM superaquecendo na traseira do PCB.
- **Insumos:** Evitar misturar pastas térmicas diferentes no die da GPU e priorizar pastas de maior condutividade térmica para GPUs acima de 300 W.
