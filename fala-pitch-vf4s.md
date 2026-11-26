# Fala atualizada — Pitch VF4S

Tempo sugerido: 4 a 5 minutos no total.

## 1. VF4S

“Nós somos a equipe do VF4S, Voice Filter For Streamers. A proposta é trazer a conversão de voz para o fluxo que o streamer já conhece: o OBS. Em vez de tratar a voz como uma ferramenta separada, queremos que ela faça parte da própria produção da live.”

## 2. Equipe

“Este projeto foi desenvolvido por João Pedro Moreira, João Victor Costa, João Victor Lima, Murilo Tamura e Antônio Lucas Moreira. A equipe reuniu pesquisa de mercado, requisitos, arquitetura, implementação e validação para transformar a ideia em uma solução demonstrável.”

## 3. Problema

“Hoje, para mudar a voz numa transmissão, é comum depender de um aplicativo extra, de um microfone virtual e de roteamento entre programas. Isso torna o caminho do áudio mais frágil: se uma configuração falhar, a live é afetada. Nossa dor central é exatamente essa: a voz não deveria se perder no caminho.”

## 4. Proposta

“A nossa resposta é reduzir a experiência a uma fonte, um filtro e um fluxo. O usuário parte da fonte de áudio que já usa no OBS, adiciona o VF4S como filtro, escolhe a configuração e testa o resultado antes de entrar ao vivo.”

## 5. Público

“O foco principal são streamers que interpretam personagens, principalmente em conteúdo de jogos e roleplay. Também atendemos comunidades de roleplay que produzem conteúdo e criadores que gravam vídeos, esquetes ou narrações no OBS. Não é uma promessa de funcionar em todo aplicativo; é uma solução especializada para quem já produz dentro do OBS.”

## 6. Arquitetura

“A fonte de áudio entra no filtro nativo do OBS. O plugin, escrito em C/C++, faz a integração com o OBS e controla o fluxo. A conversão RVC roda em um worker local em Python, separado do OBS, e a saída convertida retorna para a live ou gravação. Essa separação evita colocar o processamento do modelo diretamente no callback de áudio.”

## 7. O que precisa ser bom

“A tecnologia por si só não basta. O usuário precisa conseguir configurar o filtro com clareza, manter áudio contínuo, instalar a solução sem preparar um ambiente de desenvolvimento e usar modelos com origem e licença documentadas. São esses pontos que tornam a solução confiável para uma live.”

## 8. O que acontece por trás do filtro

“Aqui temos a interface real do VF4S funcionando dentro do OBS. Primeiro, o usuário escolhe um modelo RVC no formato `.pth`; o arquivo `.index` é opcional e pode auxiliar a conversão. O HuBERT extrai características da fala, como uma representação do conteúdo que foi dito. O RMVPE estima o pitch, ou F0, que é a frequência fundamental da voz. Com essas informações, o modelo RVC produz a voz convertida. Hoje o worker usa PyTorch em CPU, então é importante testar a cena e reservar recursos para o OBS antes de iniciar a live.”

## 9. Validação

“A próxima etapa é validar a proposta com evidências. Queremos observar se o filtro no OBS é mais simples do que usar um microfone virtual, se pessoas conseguem instalar e testar a ferramenta seguindo a documentação, e se qualidade, continuidade e latência são adequadas no equipamento avaliado. Também precisamos entender se o valor entregue justifica suporte e atualizações.”

## 10. Plano de execução

“O trabalho segue três momentos: consolidar requisitos e arquitetura, construir plugin, comunicação e worker, e por fim medir e refinar com testes de desempenho, usabilidade e documentação. Cada entrega precisa de um critério de aceite; não basta apenas o código existir.”

## 11. Encerramento

“Em resumo, o VF4S quer colocar a voz do personagem no lugar certo: diretamente no fluxo do OBS. A demonstração que vamos fazer agora é de uma fonte de áudio entrando no filtro e saindo convertida, sempre deixando claras as limitações e as condições de teste.”
