O SQL está correto. A resposta também?

Imagine que um gestor faça uma pergunta aparentemente simples: quanto vendemos em novembro?

Utilizando a mesma base de sete pedidos fictícios, cheguei a três resultados:

R$ 2.760 em pedidos registrados.
R$ 1.940 em vendas concluídas.
R$ 1.740 em vendas líquidas de devoluções.

As três consultas executam corretamente. Cada uma representa uma definição diferente.

Esse problema tem relação com algo que antecede a inteligência artificial: a representação do significado nos modelos de dados.

Em 1979, Edgar F. Codd investigava formas de representar mais significado no modelo relacional. Décadas depois, com modelos de linguagem gerando SQL, passamos a delegar também parte da interpretação das perguntas.

Para explorar esse problema, construí um laboratório interativo sobre ambiguidade semântica na interpretação de dados.

Você pode alterar as definições, visualizar os registros considerados, inspecionar as consultas e reproduzir os resultados.

Antes de calcular uma métrica, precisamos saber o que ela significa.

Laboratório: https://lucasvidalsilva.github.io/lab-semantica-dados/

Código e referências: https://github.com/lucasvidalsilva/lab-semantica-dados

#EngenhariaDeDados #SQL #DataEngineering
