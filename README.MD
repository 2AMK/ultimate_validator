# Ultimate Validator

O Ultimate Validator é um framework de validação de dados e bases de dados para Python, projetado para assegurar a integridade e consistência entre diferentes bases de dados. Ele oferece uma maneira fácil de comparar e validar dados de forma eficiente e extremamente personalizada, com suporte a múltiplos tipos de dados e regras de validação. É flexível e extensível, permitindo que os usuários criem suas próprias regras de validação personalizadas.

A ideia nasceu da necessidade de validar e comparar grandes volumes de dados de forma rápida e precisa, especialmente em cenários onde a qualidade dos dados é crucial. O Ultimate Validator é ideal na área de Analytics Engineering em que precisamos garantir a integridade e a precisão dos dados, além de certificar que as regras de negócio estão sendo seguidas corretamente.

A arquitetura fará o uso de uma estrutura modular, permitindo que os usuários escolham e configurem as regras de validação que melhor se adequem às suas necessidades. O framework também incluirá uma funcionalidade de comparação entre bases de dados, permitindo que os usuários identifiquem rapidamente quaisquer discrepâncias ou inconsistências.

Também o Ultimate Validator fará o uso do Polars, uma biblioteca de processamento de dados em Rust, para garantir alta performance e eficiência na manipulação de grandes volumes de dados. O Polars é conhecido por sua velocidade e baixo consumo de memória, o que o torna ideal para tarefas de validação e comparação de dados.

## Principais funcionalidades

- **Validação de tipos de dados**: Suporte a múltiplos tipos (strings, números, datas, etc.)
- **Regras de validação customizáveis**: Crie suas próprias regras de negócio
- **Comparação entre bases de dados**: Valide dados entre fontes diferentes
- **Relatórios detalhados**: Saiba exatamente quais dados falharam e por quê
- **Extensível**: Integre com suas ferramentas e pipelines existentes


## Exemplos de Uso

Em desenvolvimento


## Estrutura do projeto

ultimate_validator/
├── src/
│   ├── core/           # Núcleo do framework
│   ├── rules/          # Regras de validação
│   └── utils/          # Utilidades
├── tests/              # Testes unitários
├── docs/               # Documentação
└── examples/           # Exemplos de uso

## Roadmap
- [ ] Implementação das regras de validação básicas
- [ ] Suporte a múltiplos tipos de dados
- [ ] Comparação entre bases de dados
- [ ] Geração de relatórios detalhados
    - [ ] Relatórios em nível de severidade configurável (erro, aviso, informação)
- [ ] Permitir o uso de diff mode para comparar dados entre bases de dados e destacar as diferenças
- [ ] Integração com ferramentas de ETL e pipelines de dados
- [ ] Documentação completa e exemplos de uso

## Contribuição
Contribuições são bem-vindas! Se você deseja contribuir para o Ultimate Validator, por favor, siga as diretrizes de contribuição no arquivo CONTRIBUTING.md. Estamos abertos a sugestões, melhorias e correções de bugs.

Também faça um fork do repositório, crie uma branch para sua feature ou correção de bug, e envie um pull request. Certifique-se de incluir testes para suas mudanças e seguir as convenções de codificação do projeto.

## Licença
O Ultimate Validator é licenciado sob a MIT License. Veja o arquivo LICENSE para mais detalhes.

## Contato
Para dúvidas, sugestões ou suporte, por favor, entre em contato através do email: oficial.aamikami.amk@gmail.com

