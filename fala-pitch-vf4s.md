# Fala atualizada — Pitch VF4S

Tempo sugerido: 4 a 5 minutos no total.

## 1. VF4S

“Nós somos a equipe do VF4S, Voice Filter For Streamers. Nossa ideia é simples: permitir que um streamer mude a própria voz sem sair do OBS, que já é o programa usado para montar e transmitir a live.”

## 2. Equipe

“O projeto foi desenvolvido por João Pedro Moreira, João Victor Costa, João Victor Lima, Murilo Tamura e Antônio Lucas Moreira. Nós juntamos pesquisa, planejamento, desenvolvimento e testes para chegar a uma primeira versão demonstrável.”

## 3. Problema

“Hoje, mudar a voz normalmente exige abrir outro aplicativo, criar um microfone virtual e ligar tudo ao OBS. Quanto mais etapas existem, maior a chance de configurar algo errado ou o áudio falhar no momento da live. A gente quer encurtar esse caminho.”

## 4. Proposta

“Com o VF4S, o streamer escolhe o microfone que já usa, adiciona um filtro e testa a voz dentro do próprio OBS. Em vez de montar uma cadeia de programas, ele configura a mudança de voz no mesmo lugar onde prepara a transmissão.”

## 5. Público

“Nosso foco são streamers que usam voz para interpretar personagens, principalmente em jogos e roleplay. Também pensamos em quem grava vídeos, esquetes ou narrações. Não estamos prometendo uma ferramenta para qualquer aplicativo: o foco é quem já produz conteúdo no OBS.”

## 6. Como o sistema funciona

“O plugin é a ponte entre o OBS e a tecnologia que muda a voz. Ele recebe o áudio do microfone dentro do OBS, manda esse áudio para um processo local que faz a conversão e devolve o resultado para a transmissão ou gravação. Em termos simples: ele coloca a mudança de voz dentro do fluxo normal da live.”

## 7. O que precisa ser bom

“Para isso ser útil de verdade, não basta a voz mudar. A configuração precisa ser fácil de entender, o áudio precisa continuar saindo sem travar, a instalação precisa ser simples e os modelos de voz usados precisam ter origem e licença claras.”

## 8. O que o VF4S faz

“Esta é a tela real do filtro dentro do OBS. O RVC é uma tecnologia de machine learning que aprende o padrão de uma voz e consegue transformar outra voz mantendo o que a pessoa está falando. O papel do plugin VF4S é fazer essa conexão: ele pega a voz do microfone, envia para o RVC e devolve a voz transformada para o OBS.”

“O HuBERT e o RMVPE são recursos internos que ajudam o RVC a entender, respectivamente, o conteúdo da fala e o tom da voz. O processamento acontece localmente no computador. Nesta versão, ele roda pela CPU; por isso é importante testar a cena antes de iniciar uma live.”

## 9. Validação

“Agora precisamos testar se essa proposta funciona na prática. Vamos observar se o filtro é mais simples que usar microfone virtual, se as pessoas conseguem instalar e usar a ferramenta com a documentação e se o áudio fica bom o bastante no computador testado.”

## 10. Plano de execução

“O plano tem três momentos: definir bem o que o produto deve fazer, construir a integração com o OBS e, por fim, testar e melhorar. Cada etapa precisa deixar uma evidência clara de que funcionou; não basta só escrever o código.”

## 11. Encerramento

“Em resumo, o VF4S coloca a mudança de voz no lugar onde o streamer já trabalha: dentro do OBS. Agora vamos mostrar uma fonte de áudio entrando no filtro e saindo com a voz convertida.”
