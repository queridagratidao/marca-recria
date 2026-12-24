# -*- coding: utf-8 -*-
"""Conteúdo das páginas extras. Situações de negócio são ilustrativas. Nada de passo a passo."""

# Peças reais da Recria (assets/pecas/NN.jpg): o que cada uma faz
PECAS = {
 1: ("Uma pergunta que o cliente já se faz", ["Começa pela dúvida, antes de falar do produto", "Promete algo concreto e fácil de entender", "Termina com um convite claro"]),
 2: ("Curiosidade com um assunto atual", ["Abre com um \"e se\" que faz parar", "Fala com quem tem pouco tempo", "Mostra o resultado esperado"]),
 3: ("Uma comparação que fica na cabeça", ["Usa uma imagem forte, o Frankenstein", "Faz a pessoa olhar para a própria marca", "Liga o incômodo à solução"]),
 4: ("Promessa de tempo poupado", ["Toca na maior queixa, a falta de tempo", "Diz para quem é", "Convida para saber mais"]),
 5: ("O vídeo sem complicação", ["Fala de um formato que muita gente evita", "Coloca o ganho no título", "Mantém a mesma identidade das outras peças"]),
 6: ("Falando com um público específico", ["Chama o dono de negócio local pelo nome", "Apresenta uma possibilidade nova", "Explica o que a pessoa ganha"]),
 7: ("Um alerta sobre dinheiro na mesa", ["Mostra a perda antes da oferta", "Simplifica um assunto de estratégia", "Aponta um próximo passo"]),
 8: ("Número que dá vontade de abrir", ["Usa quantidade para gerar interesse", "Diz para quais negócios serve", "Deixa o preço à vista"]),
 11: ("Uma verdade que incomoda", ["Descreve uma cena que o dono conhece", "Gera identificação na hora", "Oferece organização como saída"]),
 12: ("A história por trás do produto", ["Convida a conhecer os bastidores", "Aproxima a marca de quem vende", "Tem um caminho rápido e direto"]),
 13: ("Quebrando uma crença", ["Vai contra o que todo mundo diz", "Alivia quem está cansado de correr", "Apresenta um outro jeito"]),
 14: ("Gancho de história", ["Começa com algo que a pessoa reconhece em si", "Contrasta anúncio com boa história", "Mostra em quanto tempo dá para sentir"]),
 15: ("Pertencimento", ["Abre com uma frase para refletir", "Liga o ambiente ao negócio", "Convida para fazer parte"]),
 16: ("Clareza sobre o que trava", ["Promete uma resposta em pouco tempo", "Deixa claro que é individual", "Reduz o risco de dar o primeiro passo"]),
 17: ("A oferta completa em uma frase", ["Junta várias necessidades em um só lugar", "Lista o que está incluso", "Mostra o valor mensal"]),
 18: ("Pergunta que descreve a dor", ["A pessoa se vê na pergunta", "Fala de gargalos reais", "Apresenta acompanhamento de perto"]),
 19: ("Chamando pelo tipo de empresa", ["Diz exatamente para quem é", "Tem valor de entrada acessível", "Explica o que nós fazemos"]),
 20: ("O cliente se reconhece", ["Cita salão, manicure e loja", "Tira o medo do contrato", "Mostra como começar pequeno"]),
 21: ("Prazo e preço sem mistério", ["Destaca o período", "Separa gestão e verba", "Passa transparência"]),
 22: ("Posicionamento da marca", ["Conta no que acreditamos", "Mostra os serviços", "Convida a pedir orçamento"]),
 23: ("Uma escolha que faz pensar", ["Coloca a pessoa diante de duas situações", "Oferece algo gratuito", "Abre a porta para uma conversa"]),
 24: ("Duas dores em uma pergunta", ["Une marketing e comercial", "Traz a experiência como prova", "Convida para aprender de graça"]),
 25: ("Convite simples", ["Curto e direto", "Sem custo para entrar", "Mantém contato toda semana"]),
}

# por número do checklist
E = {}


def add(n, jornada, sinais, antes, negocios, mitos, perguntas, faq, pecas):
    E[n] = dict(jornada=jornada, sinais=sinais, antes=antes, negocios=negocios, mitos=mitos,
                perguntas=perguntas, faq=faq, pecas=pecas)


add(1,
 jornada=[("Ouve falar", "Alguém indica a sua empresa ou ela passa na frente dela."), ("Procura", "Digita o nome no Instagram para ver se é de verdade."), ("Compara", "Olha fotos, comentários e a concorrência ao lado."), ("Chama", "Escolhe quem passou mais confiança.")],
 sinais=["Alguém pede o seu Instagram e você precisa explicar que não tem", "As vendas dependem quase só de indicação", "Os concorrentes aparecem e você não", "Novidades e promoções ficam só na porta da loja", "O cliente pede foto do trabalho pelo WhatsApp", "Quem comprou uma vez some"],
 antes=[("Só conhece quem passa na frente", "Gente da região pode descobrir você"), ("Explicar o trabalho toda vez", "O perfil mostra por você"), ("Promoção que ninguém vê", "Aviso chegando a quem segue"), ("Confiança no boca a boca", "Prova visível para quem chega"), ("Cliente esquece", "A marca volta para o feed")],
 negocios=[("Salão de beleza", "Antes e depois, agenda aberta e horários vagos podem virar mensagens no mesmo dia."), ("Restaurante", "O prato do dia na tela na hora em que a fome aparece."), ("Loja de roupas", "Peças novas no story e reserva pelo direct."), ("Prestador de serviço", "Obra ou serviço entregue mostrando capricho para o próximo cliente.")],
 mitos=[("Meu cliente não está no Instagram", "Boa parte dos pequenos negócios já vende por lá, e o público pesquisa antes de comprar."), ("Precisa ter muitos seguidores", "Poucos seguidores certos, da sua região, valem mais que muitos curiosos."), ("É só para quem vende produto bonito", "Serviço também se mostra: processo, resultado, equipe e cliente satisfeito."), ("Dá para começar quando sobrar tempo", "Enquanto isso, quem procura encontra outra empresa.")],
 perguntas=["O que uma pessoa encontra hoje quando procura o nome da sua empresa?", "Quantas vendas você imagina perder por não ser visto?", "Quem na sua região está aparecendo no seu lugar?", "O que no seu trabalho merece ser mostrado?", "Quanto vale um cliente novo para o seu negócio?"],
 faq=[("Preciso aparecer em vídeo?", "Não é obrigatório. Aparecer ajuda a criar confiança, mas existem outros formatos."), ("Posso usar o meu perfil pessoal?", "Um perfil da empresa passa mais profissionalismo e traz recursos próprios."), ("Dá resultado em quanto tempo?", "Depende do negócio, da região e da constância. Não prometemos número mágico."), ("Vocês fazem por mim?", "Sim. Temos social media e anúncios, e também consultoria e e-books.")],
 pecas=[1, 4, 6, 23])

add(2,
 jornada=[("Para no conteúdo", "Algo chama atenção no feed."), ("Visita o perfil", "Lê a bio e olha os destaques."), ("Procura prova", "Quer saber se outros já compraram."), ("Decide", "Chama, clica ou vai embora.")],
 sinais=["Curtidas chegam, pedidos não", "Perguntam o preço e somem", "O perfil parece um catálogo sem convite", "Ninguém sabe dizer o que vocês fazem olhando a bio", "Só impulsiona quando a venda aperta", "Não há como saber quantas vendas vieram de lá"],
 antes=[("Post solto, sem objetivo", "Cada conteúdo com um papel"), ("Bio que só se apresenta", "Bio que mostra o que comprar"), ("Silêncio depois da curtida", "Conversa que continua no direct"), ("Anúncio para qualquer pessoa", "Anúncio para quem tem perfil"), ("Vender de vez em quando", "Venda presente toda semana")],
 negocios=[("Clínica de estética", "Conteúdo que explica o cuidado e tira o medo antes da avaliação."), ("Loja de decoração", "Ambiente montado mostrando a peça em uso e levando ao orçamento."), ("Confeitaria", "Encomendas de datas especiais abertas com prazo visível."), ("Academia", "Histórias de alunos trazendo quem estava adiando começar.")],
 mitos=[("Engajamento é venda", "Curtida é sinal de atenção. Venda precisa de um caminho até a compra."), ("Preço na conversa afasta menos", "Falta de informação também faz a pessoa desistir."), ("Impulsionar resolve", "Anúncio leva gente. Se o perfil não convence, ela sai."), ("Basta postar todo dia", "Frequência sem estratégia cansa você e o público.")],
 perguntas=["Qual foi a última venda que veio do Instagram?", "Um desconhecido entenderia o que comprar de você?", "Onde as conversas costumam parar?", "O que o cliente precisa ver para confiar?", "Quanto do seu tempo vira retorno?"],
 faq=[("Preciso começar um perfil novo?", "Na maioria dos casos não. O que existe pode ser reorganizado."), ("Anúncio é obrigatório?", "Não, mas ele acelera quando o perfil está pronto para receber."), ("Vocês olham o meu perfil?", "Sim, na consultoria e nos pacotes de social media."), ("Serve para serviço?", "Serve. Serviço vende muito pela confiança construída.")],
 pecas=[14, 13, 2, 23])

add(3,
 jornada=[("Tem uma necessidade", "A pessoa pesquisa no Google o que precisa."), ("Encontra opções", "Aparecem empresas com endereço próprio na internet."), ("Confere", "Quer ver serviços, fotos e contato sem esperar resposta."), ("Entra em contato", "Fala com quem facilitou a decisão.")],
 sinais=["Explicam os serviços várias vezes por dia no WhatsApp", "O e-mail da empresa é gratuito e sem o nome dela", "Clientes maiores pedem o site e não há", "A presença depende só de rede social", "Quem pesquisa o nome encontra informação solta", "Os anúncios levam direto para uma conversa sem contexto"],
 antes=[("Depender do algoritmo", "Ter um endereço que é seu"), ("Repetir as mesmas respostas", "Informação pronta para consulta"), ("Pedido perdido na madrugada", "Contato registrado no formulário"), ("Parecer improviso", "Parecer empresa estruturada"), ("Anúncio sem destino", "Página feita para receber")],
 negocios=[("Escritório de contabilidade", "Serviços por tipo de empresa e um formulário para pedir conversa."), ("Oficina mecânica", "Serviços, horário e rota em um toque."), ("Arquitetura", "Projetos entregues contando o estilo antes da primeira reunião."), ("Escola de cursos livres", "Turmas e inscrições disponíveis a qualquer hora.")],
 mitos=[("Rede social substitui o site", "A rede pode mudar regras ou tirar a conta do ar. O site é da empresa."), ("Site é caro demais", "Existem formatos e condições de pagamento para diferentes momentos."), ("Ninguém entra em site", "Quem está decidindo costuma conferir, principalmente em serviço."), ("Site se faz uma vez e acabou", "Informação velha passa a impressão de empresa parada.")],
 perguntas=["O que um cliente grande pensaria ao não achar o seu site?", "Quantas horas por semana vão em respostas repetidas?", "Onde o seu cliente confere se você é sério?", "O que precisa estar claro em poucos segundos?", "Se a rede social sair do ar, onde encontram você?"],
 faq=[("Preciso ter logo pronta?", "Ajuda, mas também criamos identidade visual quando falta."), ("Funciona no celular?", "Um bom site precisa funcionar bem no celular, onde a maioria navega."), ("Quem cuida depois?", "Isso é combinado antes, para nada ficar esquecido."), ("Vocês escrevem os textos?", "Sim, podemos entregar só os textos ou o site completo.")],
 pecas=["site-home", "site-links", 17, 22])

add(4,
 jornada=[("Clica", "Chega pelo Google, por anúncio ou pela bio."), ("Espera", "Se demora, volta."), ("Procura o que quer", "Precisa entender em poucos segundos."), ("Chama", "Só se o contato estiver à mão.")],
 sinais=["O último texto atualizado é de anos atrás", "No celular é preciso ampliar para ler", "O formulário chega em um e-mail que ninguém olha", "O visual não combina com a qualidade atual", "Não dá para saber quantas pessoas entram", "Para mudar uma foto é um sofrimento"],
 antes=[("Folder parado na internet", "Canal que ajuda o comercial"), ("Contato escondido", "WhatsApp à vista"), ("E-mail perdido", "Aviso para quem vende"), ("Visual de outra época", "Primeira impressão atual"), ("Sem números", "Decisão com base em dados")],
 negocios=[("Imobiliária", "Imóveis atualizados e contato direto com o responsável."), ("Clínica", "Especialidades claras e agendamento sem telefonema."), ("Indústria", "Catálogo atual e pedido de cotação que chega ao vendedor."), ("Pousada", "Fotos recentes, disponibilidade e reserva mais simples.")],
 mitos=[("Se está no ar, está bom", "No ar e sem contato gerado é oportunidade parada."), ("Cliente tem paciência", "No celular, a pressa decide."), ("Trocar o site é começar do zero", "Muita coisa do conteúdo atual pode ser aproveitada."), ("Só design resolve", "Visual importa, e o caminho até o contato também.")],
 perguntas=["Quando foi a última vez que um orçamento veio do site?", "Você teria orgulho de mandar o link hoje?", "Quem recebe o que é preenchido?", "O que o concorrente mostra que você não mostra?", "Quanto vale cada contato perdido?"],
 faq=[("Dá para melhorar sem refazer?", "Às vezes sim. Depende da base e do objetivo."), ("Vou perder o meu domínio?", "Não. O domínio é seu e pode ser mantido."), ("Automatizar é complicado?", "Para quem usa, deve ser simples. A parte técnica fica conosco."), ("Fazem também os anúncios?", "Sim, o tráfego pago pode andar junto com o site.")],
 pecas=["site-home", "site-produto", 17, 22])

add(5,
 jornada=[("Pesquisa perto", "Digita o serviço e o bairro ou a cidade."), ("Vê o mapa", "Poucas empresas aparecem primeiro."), ("Lê avaliações", "A opinião de outros pesa."), ("Vai ou liga", "Toca em rota, ligação ou mensagem.")],
 sinais=["O endereço ou telefone está errado", "Aparece como fechado em horário de atendimento", "Há avaliações sem resposta", "As fotos são antigas ou de desconhecidos", "O concorrente aparece e você não", "Ninguém sabe quem tem o acesso ao perfil"],
 antes=[("Invisível no mapa", "Presente para quem está perto"), ("Informação desencontrada", "Dados certos e atuais"), ("Reclamação sem resposta", "Cuidado visível com o cliente"), ("Sem fotos", "Lugar conhecido antes da visita"), ("Depender de quem passa", "Ser escolhido na busca")],
 negocios=[("Farmácia de bairro", "Horário e telefone certos na hora da urgência."), ("Dentista", "Avaliações recentes tranquilizando quem tem receio."), ("Pet shop", "Fotos dos atendimentos e mensagem para marcar banho."), ("Material de construção", "Rota e contato para quem está em obra e com pressa.")],
 mitos=[("É só cadastrar e pronto", "Perfil abandonado perde força e confiança."), ("Avaliação ruim acaba com o negócio", "Uma resposta educada mostra quem a empresa é."), ("Só serve para loja física", "Prestadores que atendem na região também podem usar."), ("Aparecer depende de sorte", "Informação completa e atividade ajudam, sem garantia de posição.")],
 perguntas=["O que aparece hoje quando procuram o seu serviço na cidade?", "Quantas avaliações novas chegaram neste mês?", "Alguma informação está errada agora?", "Que foto representa melhor o seu negócio?", "Quem cuida do perfil?"],
 faq=[("O perfil é pago?", "O Perfil da Empresa no Google é gratuito. Anúncios são à parte."), ("Posso apagar avaliação?", "Só em casos que ferem as regras do Google, que decide."), ("Preciso de endereço aberto?", "Há opção para quem atende no local do cliente."), ("Vocês cuidam disso?", "Podemos orientar na consultoria e incluir na estratégia.")],
 pecas=[6, 20, "site-links", 22])

add(6,
 jornada=[("Sente o aperto", "Trabalha muito e o caixa não acompanha."), ("Tenta de tudo", "Desconto, post, anúncio, uma coisa de cada vez."), ("Cansa", "Sem saber o que funcionou."), ("Busca um olhar de fora", "Para enxergar onde está o problema.")],
 sinais=["As vendas sobem e descem sem explicação", "O preço foi definido no chute", "Tudo passa pela mesma pessoa", "Há clientes, mas pouco lucro", "Muitas ações começadas e nenhuma medida", "A equipe não sabe qual é a meta"],
 antes=[("Apagar incêndio", "Saber o que vem primeiro"), ("Palpite", "Decisão com critério"), ("Tudo urgente", "Prioridade clara"), ("Esforço espalhado", "Foco no que trava"), ("Sozinho com a dúvida", "Experiência ao alcance")],
 negocios=[("Loja", "Muito movimento e pouca margem: o problema pode estar no preço ou no mix."), ("Serviço", "Muito orçamento e pouco fechamento: vale olhar o atendimento."), ("Alimentação", "Venda forte em alguns dias e vazio em outros: há espaço para ação."), ("Profissional liberal", "Agenda dependendo de indicação: falta um canal próprio.")],
 mitos=[("Preciso de mais seguidores", "Às vezes o gargalo está depois, na conversa ou no preço."), ("Consultoria é só para empresa grande", "Quanto menor a sobra, mais caro custa errar."), ("Eu conheço o meu negócio, basta", "Conhecer de dentro é ótimo, e também esconde coisas."), ("Vai dar trabalho dobrado", "A ideia é parar de gastar energia no lugar errado.")],
 perguntas=["O que você resolveria primeiro se pudesse escolher um problema?", "O que já tentou e não funcionou?", "Onde o dinheiro parece escapar?", "O que só você sabe fazer na empresa?", "Como seria um bom próximo semestre?"],
 faq=[("Como é a consultoria?", "Uma conversa individual sobre a sua dor, com direção ao final."), ("Preciso levar números?", "Leve o que tiver. A falta deles também já conta uma história."), ("Vocês executam depois?", "Se você quiser, temos serviços para isso."), ("Qual a diferença para a mentoria?", "A consultoria é pontual. A mentoria acompanha por meses.")],
 pecas=[16, 11, 24, 7])

add(7,
 jornada=[("Começou", "Fez o negócio nascer no esforço."), ("Vendeu", "Ganhou clientes e rotina cheia."), ("Travou", "O mesmo jeito já não faz crescer."), ("Expandir", "Precisa de plano e direção.")],
 sinais=["O faturamento ficou no mesmo patamar", "Há ideias demais e execução de menos", "Falta com quem discutir decisões", "Cursos comprados e não aplicados", "O negócio depende de você para tudo", "Há vontade de lançar algo novo e medo de errar"],
 antes=[("Ideias soltas", "Um plano para o seu caso"), ("Começar e parar", "Ritmo com encontros marcados"), ("Decidir sozinho", "Trocar com experiência"), ("Errar caro", "Ajustar cedo"), ("Operar apenas", "Pensar a expansão")],
 negocios=[("Prestador de serviço", "Quer sair da hora vendida e ter uma oferta que ganhe escala, sem depender da própria agenda. Qual oferta é essa, nós pensamos juntos."), ("Loja local", "Quer abrir o canal digital sem abandonar o balcão."), ("Infoprodutor", "Quer organizar produtos e preços em uma sequência."), ("Pequena equipe", "Quer um comercial que não dependa só do dono.")],
 mitos=[("Mentoria é aula", "É acompanhamento do seu negócio, com o seu plano."), ("Alguém vai fazer tudo por mim", "Na mentoria você executa com direção. Para fazer por você, temos serviços."), ("Só vale para quem fatura alto", "Vale para quem já vende e quer crescer com método."), ("Uma reunião resolve", "Expansão pede tempo para aplicar e ajustar.")],
 perguntas=["Onde você quer que o negócio esteja em um ano?", "O que precisa mudar em você para isso?", "Quanto custou a última decisão errada?", "Você tem agenda para executar?", "O que faria se tivesse mais segurança?"],
 faq=[("Os encontros são individuais?", "Sim, por vídeo, com cerca de 1 hora."), ("E entre os encontros?", "Há espaço para dúvidas pelo WhatsApp em horário comercial."), ("Qual formato escolher?", "6 meses tem ritmo mais intenso. 12 meses dá mais tempo para aplicar."), ("Como participo?", "Enviando a sua aplicação. São 3 vagas por mês na condição especial.")],
 pecas=[18, 7, 11, 22])

add(8,
 jornada=[("Quer mudar", "Percebe que precisa vender melhor."), ("Procura conteúdo", "Encontra de tudo um pouco."), ("Se perde", "Sem ordem, nada sai do papel."), ("Aprende com direção", "Material feito para o seu tipo de negócio.")],
 sinais=["Muitos vídeos salvos e nada aplicado", "Cada semana uma estratégia diferente", "Medo de gastar com anúncio sem entender", "A equipe atende cada um de um jeito", "Falta vocabulário para contratar alguém", "A verba é curta e a vontade é grande"],
 antes=[("Informação solta", "Conteúdo organizado"), ("Copiar o concorrente", "Entender o próprio público"), ("Gastar para testar", "Investir com critério"), ("Depender de terceiros para tudo", "Saber pedir e avaliar"), ("Esperar ter verba", "Começar com o que há")],
 negocios=[("Manicure", "Quer preencher horários vagos gastando pouco."), ("Artesanato", "Quer apresentar o produto de um jeito que desperte desejo."), ("Food truck", "Quer avisar onde vai estar e juntar clientes fiéis."), ("Autônomo", "Quer entender preço e oferta antes de anunciar.")],
 mitos=[("Precisa ser da área", "Os materiais são feitos para dono de negócio."), ("Só estudar já basta", "O ganho vem de aplicar, um pouco por vez."), ("Material barato não serve", "O que importa é ser útil para o seu momento."), ("Depois eu vejo isso", "O concorrente que aprende hoje sai na frente.")],
 perguntas=["Quanto tempo por semana você consegue reservar?", "Qual assunto destravaria mais o seu caixa?", "Quem da equipe pode aprender junto?", "O que você já sabe e não usa?", "Qual é o primeiro resultado que quer ver?"],
 faq=[("Os e-books são longos?", "São diretos, feitos para quem tem rotina cheia."), ("Tem curso em vídeo?", "Temos cursos, como o Recria Ads."), ("E se eu travar?", "Há consultoria individual para uma dor específica."), ("Dá para começar de graça?", "Sim: checklists, aulas e o grupo Recriadores.")],
 pecas=[1, 8, 14, 25])

add(9,
 jornada=[("Vê o anúncio", "No momento em que está no celular."), ("Se identifica", "A mensagem fala da sua necessidade."), ("Clica", "Vai para um lugar preparado."), ("Conversa e compra", "A resposta rápida fecha.")],
 sinais=["A venda depende de indicação", "Há horários ou estoque parados", "O botão impulsionar é a única tentativa", "Não se sabe quanto custou cada cliente", "O anúncio traz curioso de longe", "As mensagens do anúncio ficam sem resposta"],
 antes=[("Esperar o cliente", "Ir até quem tem interesse"), ("Falar com todo mundo", "Falar com a região certa"), ("Gastar sem saber", "Acompanhar o investimento"), ("Só em data especial", "Presença planejada"), ("Contrato longo para testar", "Opção por semana")],
 negocios=[("Barbearia", "Anúncio no raio da loja para os dias mais fracos."), ("Loja de presentes", "Campanha de data comemorativa começando antes."), ("Escola", "Matrículas abertas para famílias da região."), ("Delivery", "Oferta perto da hora da refeição.")],
 mitos=[("Precisa de muito dinheiro", "Há formas de começar pequeno e crescer conforme o retorno."), ("Anúncio queima a marca", "O que cansa é anúncio sem cuidado e sem público."), ("Deu errado uma vez, não funciona", "Público, mensagem e destino mudam o resultado."), ("Venda é garantida", "Ninguém sério garante. Acompanhamos e ajustamos.")],
 perguntas=["Quanto vale um cliente novo para você?", "Em que dias o movimento cai?", "Até que distância faz sentido atender?", "Quem vai responder as mensagens?", "O que você quer vender primeiro?"],
 faq=[("A verba está inclusa?", "Não. A verba do anúncio é sua e a gestão é cobrada à parte."), ("Precisa de contrato?", "No Recria EUpresa, não: é por semana."), ("Preciso de vídeo?", "Vídeo ajuda, mas não é a única opção."), ("Vejo os resultados?", "Sim, entregamos o relatório do período.")],
 pecas=[20, 21, 19, 14])

add(10,
 jornada=[("Segue", "Gostou de algo e apertou seguir."), ("Acompanha", "Vai conhecendo a marca."), ("Lembra", "Na hora da necessidade, pensa em você."), ("Volta", "Compra de novo e indica.")],
 sinais=["Último post de meses atrás", "Posts feitos na correria", "Cada arte com uma cara", "Só aparece para vender", "Ninguém olha os números", "Os vídeos ficam só na intenção"],
 antes=[("Improviso diário", "Calendário pensado"), ("Visual misturado", "Identidade reconhecível"), ("Sumiço", "Presença constante"), ("Só oferta", "Valor, desejo e venda"), ("Dono sobrecarregado", "Dono cuidando do negócio")],
 negocios=[("Floricultura", "Datas do ano preparadas com antecedência."), ("Nutricionista", "Conteúdo que educa e aproxima, sem promessa milagrosa."), ("Loja infantil", "Bastidores e novidades que viram conversa."), ("Serviço técnico", "Dicas de cuidado que lembram quem chamar.")],
 mitos=[("Social media é só postar", "Envolve intenção, público, visual e análise."), ("Precisa dançar para aparecer", "Há muitos formatos que combinam com a sua marca."), ("Posta quem tem tempo", "Com um pacote, a empresa aparece mesmo na semana cheia."), ("Resultado é só curtida", "Lembrança e confiança também contam, e as vendas se acompanham.")],
 perguntas=["O que o seu perfil diz sobre a empresa hoje?", "Quantas horas você gasta pensando no que postar?", "Que assunto os clientes sempre perguntam?", "Qual marca você admira no feed?", "O que você gostaria que lembrassem de você?"],
 faq=[("Eu aprovo antes?", "O combinado é você saber o que vai ao ar."), ("Preciso enviar material?", "Fotos e vídeos reais do negócio deixam tudo mais verdadeiro."), ("Inclui anúncios?", "São serviços diferentes que podem andar juntos."), ("E se eu quiser aprender?", "Temos e-books de calendário, posts e reels.")],
 pecas=[4, 5, 13, 1])

add(11,
 jornada=[("Chama", "Manda mensagem com vontade de comprar."), ("Espera", "Cada hora esfria um pouco."), ("Recebe resposta", "E avalia o cuidado."), ("É acompanhado", "Ou fecha com outro.")],
 sinais=["Mensagens respondidas no dia seguinte", "Orçamentos que ninguém retoma", "Contatos anotados em vários lugares", "Vendedor ocupado com quem não tem perfil", "Ninguém sabe por que perdeu a venda", "Fim de semana sem resposta"],
 antes=[("Depender da memória", "Tudo registrado"), ("Resposta quando der", "Retorno rápido"), ("Um contato só", "Cadência de follow up"), ("Todos iguais", "Leads qualificados"), ("Sem visão", "Funil que dá para enxergar")],
 negocios=[("Clínica", "Pedido de horário à noite recebe retorno imediato."), ("Móveis planejados", "Orçamento em aberto volta a ser lembrado."), ("Escola de idiomas", "Interessados separados por momento de decisão."), ("Representação comercial", "Cada oportunidade com responsável e próximo passo.")],
 mitos=[("Automação afasta o cliente", "Bem feita, ela responde rápido e passa para uma pessoa."), ("Quem quer, volta", "Muita gente só esquece ou fecha com quem insistiu com educação."), ("É coisa de empresa grande", "Equipe pequena é quem mais perde mensagem."), ("Ter CRM resolve", "Ferramenta sem rotina vira cadastro parado.")],
 perguntas=["Em quanto tempo vocês respondem de verdade?", "Quantos orçamentos estão abertos agora?", "Quem retoma a conversa?", "Qual pergunta chega toda hora?", "Quanto vale recuperar uma venda por semana?"],
 faq=[("Preciso trocar o meu WhatsApp?", "Depende da solução. Avaliamos antes."), ("Treinam o time?", "Trabalhamos com treinamento comercial."), ("Funciona com direct?", "Há automação de comentários e direct."), ("Começa por onde?", "Por um diagnóstico de onde os contatos se perdem.")],
 pecas=[24, 17, 11, 18])

add(12,
 jornada=[("Comprou", "Confiou em você uma vez."), ("Ficou quieto", "A rotina seguiu."), ("É lembrado", "Recebe um motivo para voltar."), ("Recompra e indica", "O relacionamento cresce.")],
 sinais=["Os contatos estão no celular e em cadernos", "Só fala com o cliente quando ele chama", "Ninguém sabe quem não compra há meses", "Aniversários e datas passam em branco", "Novidades não chegam a quem já comprou", "Todo o esforço vai para buscar gente nova"],
 antes=[("Venda única", "Cliente que volta"), ("Lista esquecida", "Base organizada"), ("Contato só com oferta", "Relacionamento"), ("Depender de gente nova", "Receita de quem já conhece"), ("Sem indicação", "Cliente que recomenda")],
 negocios=[("Ótica", "Lembrete de revisão traz o cliente de volta."), ("Estética automotiva", "Manutenção combinada no tempo certo."), ("Loja de cosméticos", "Aviso de reposição quando o produto deve estar acabando."), ("Consultório", "Retorno lembrado com cuidado e respeito.")],
 mitos=[("Cliente antigo lembra de mim", "Ele recebe mensagens de muitas marcas."), ("Vai parecer chato", "Chato é oferta sem sentido. Utilidade é bem recebida."), ("Preciso de lista enorme", "Poucos clientes bem cuidados já fazem diferença."), ("Desconto é o único jeito", "Novidade, cuidado e conveniência também trazem de volta.")],
 perguntas=["Quantos clientes compraram de você no último ano?", "Quantos voltaram?", "Quanto um cliente deixa ao longo do tempo?", "O que você poderia oferecer depois da primeira compra?", "Quem indica você hoje?"],
 faq=[("E a proteção de dados?", "O contato precisa respeitar a LGPD e a escolha de quem não quer receber."), ("Sem planilha, dá?", "Dá para organizar a partir do que você tem."), ("Vocês fazem a comunicação?", "Sim, dentro da estratégia contratada."), ("Serve para serviço?", "Serve, principalmente quando há retorno periódico.")],
 pecas=[15, 25, 7, 16])

add(13,
 jornada=[("Entrada", "Um produto simples para o primeiro sim."), ("Principal", "A solução que resolve o problema."), ("Premium", "Mais acompanhamento e valor."), ("Recorrência", "Um motivo para ficar.")],
 sinais=["A venda depende de um único item", "Quem compra uma vez não tem o que comprar depois", "O preço afasta quem ainda não confia", "Clientes pedem algo que você não oferece", "O caixa zera a cada mês", "Falta opção para quem quer mais"],
 antes=[("Uma porta só", "Várias formas de começar"), ("Venda única", "Sequência de compras"), ("Recomeçar todo mês", "Receita que se repete"), ("Tudo ou nada", "Uma opção para cada momento"), ("Cliente vai embora", "Cliente sobe de nível")],
 negocios=[("Fotógrafo", "Ensaio curto de entrada e álbum como próximo passo."), ("Personal", "Aula avaliativa, plano mensal e acompanhamento premium."), ("Cafeteria", "Café do dia, combo e clube de assinatura."), ("Consultor", "E-book, diagnóstico e acompanhamento.")],
 mitos=[("Mais produtos é mais trabalho", "Uma oferta organizada aproveita o que você já faz."), ("Produto barato desvaloriza", "Com papel claro, ele abre a porta para o principal."), ("Meu negócio não tem esteira", "Quase sempre há um antes e um depois do que você vende."), ("É preciso lançar tudo junto", "Um passo de cada vez.")],
 perguntas=["O que o cliente precisa antes de comprar de você?", "E depois de comprar?", "O que ele já pede e você não vende?", "O que você faz de graça e tem valor?", "Qual oferta daria previsibilidade ao caixa?"],
 faq=[("Serve para loja física?", "Serve, com combos, assinaturas e serviços."), ("Preciso criar produto digital?", "Não necessariamente."), ("E o preço?", "Precisa considerar custo, valor percebido e público."), ("Vocês ajudam a desenhar?", "Sim, na consultoria e na mentoria, e há e-book sobre o tema.")],
 pecas=[7, 8, 17, 15])
