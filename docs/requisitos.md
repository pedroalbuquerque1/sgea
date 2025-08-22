# Sistema de Gestão de Eventos Acadêmicos (SGEA)

## Visão geral do SGEA

Um sistema web que permita o gerenciamento de eventos acadêmicos como seminários, 
palestras, minicursos e semanas acadêmicas.

## Requisitos funcionais

    Cadastro e autenticação de usuários (alunos, professores, organizadores);
        Deve haver um cadastro de usuários que incluem ao menos os seguintes 
        dados: Nome; telefone; instituição de ensino (alunos e professores -
        obrigatório); usuário de login; senha; perfil.
        o Novos usuários podem realizar seu cadastro e inscrição em eventos 
        existentes.
    Criação e gerenciamento de eventos (organizadores);
        o Dados necessários: tipo de evento (seminário, palestra, ....); data do evento 
        (inicial e final); horário; local; quantidade de participantes; organizador 
        responsável.
    Inscrição em eventos (alunos e professores);
        Vinculação do evento ao usuário.
    Emissão de certificados (organizadores);
        Vinculação do evento ao usuário.
        Só é possível emitir certificados para usuários inscritos.
    Aplicação de boas práticas de desenvolvimento (MVC com Django, documentação, 
    etc.).