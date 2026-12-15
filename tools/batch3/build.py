"""Remessa 3 (17/12 a 23/12): carrosséis, imagens e Stories das duas contas."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *  # noqa

FOOT_F = ("\n\nAtendimento psicológico online, em português, para todo o Brasil e brasileiros(as) no exterior.\n"
          "👉 Quer conversar? Agende sua sessão pelo link na bio: @psi_flavianardacci\n\n"
          "⚠️ Em crise? No Brasil: CVV 188 (24h, gratuito) ou SAMU 192. No exterior: ligue para o número de emergência local.\n\n"
          "Flávia Nardacci · Psicóloga · CRP 05/75090\n\n")

# ===================== FLÁVIA =====================
FL_POSTS = {
    '2026-12-17-natal-a-distancia': dict(
        slides=[
            dict(title='Natal **à distância**', body='Como atravessar a ceia quando a família está longe.', swipe=True),
            dict(title='Por que **pesa**', body='O Natal mexe com memória, cheiro de casa e tradição. Estar longe pode intensificar a saudade.'),
            dict(title='Antes da **data**', bullets=['Combine a chamada de vídeo com antecedência.', 'Escolha um prato que lembre casa.', 'Convide alguém para celebrar com você.']),
            dict(title='No **dia**', bullets=['Permita-se sentir saudade, sem se cobrar.', 'Evite se comparar com as fotos das redes.', 'Faça uma pausa se precisar.']),
            dict(title='Quando buscar **ajuda**', body='Tristeza que dura semanas, isolamento ou perda de interesse merecem atenção profissional.'),
            dict(title='Você não precisa passar por isso **sozinho(a).**', body='Terapia online, em português, onde você estiver.', cta=True),
        ],
        caption=("O Natal costuma pesar mais para quem está longe de casa. 💜\n\n"
                 "Dá para se organizar antes: combinar a chamada, criar um ritual seu e pedir apoio se a tristeza durar.\n\n"
                 "📌 Salve para consultar na ceia.\n📤 Envie para quem vai passar o Natal longe."
                 + FOOT_F + "#brasileirosnoexterior #natal #saudemental #morarfora #psicologaonline")),
    '2026-12-19-ansiedade-fim-de-ano': dict(
        slides=[
            dict(title='Ansiedade no **fim de ano**', body='Cinco sinais de que você precisa desacelerar.', swipe=True),
            dict(title='Por que **aparece**', body='Balanço do ano, cobranças, gastos e encontros. Tudo ao mesmo tempo.'),
            dict(title='Sinais no **corpo**', bullets=['Sono leve ou agitado.', 'Coração acelerado e tensão.', 'Cansaço que o descanso não resolve.']),
            dict(title='Sinais na **mente**', bullets=['Pensamentos em looping.', 'Irritação por pouca coisa.', 'Dificuldade de aproveitar o que é bom.']),
            dict(title='O que **ajuda**', bullets=['Diminuir a lista: escolha o essencial.', 'Respirar fundo por 1 minuto, 3 vezes ao dia.', 'Conversar com alguém de confiança.']),
            dict(title='Se persistir, **busque apoio.**', body='Ansiedade intensa e constante tem cuidado. Terapia online ajuda.', cta=True),
        ],
        caption=("Fim de ano costuma acelerar a mente e o corpo. 💜\n\n"
                 "Reconhecer os sinais cedo ajuda a desacelerar antes de o cansaço pesar.\n\n"
                 "📌 Salve este post.\n📤 Envie para quem anda no automático."
                 + FOOT_F + "#ansiedade #fimdeano #saudemental #autocuidado #psicologaonline")),
    '2026-12-22-voltar-ao-brasil-nas-festas': dict(
        slides=[
            dict(title='Voltar ao Brasil **nas festas**', body='Expectativa x realidade, sem se cobrar.', swipe=True),
            dict(title='A **expectativa**', body='Rever família e amigos, matar a saudade e sentir que tudo está como antes.'),
            dict(title='A **realidade**', bullets=['Pessoas mudaram. Você também.', 'O tempo passou e nem tudo é igual.', 'Pode vir alegria e estranhamento juntos.']),
            dict(title='O que **ajuda**', bullets=['Alinhar expectativas antes da viagem.', 'Reservar tempo para descansar.', 'Dividir o que sente com alguém de confiança.']),
            dict(title='Quando buscar **ajuda**', body='Se a volta trouxer tristeza intensa ou dificuldade de retomar a rotina, converse com um(a) profissional.'),
            dict(title='Alegria e estranhamento **podem coexistir.**', body='Terapia online, em português, antes e depois da viagem.', cta=True),
        ],
        caption=("Voltar ao Brasil nas festas pode trazer alegria e estranhamento ao mesmo tempo. 💛\n\n"
                 "As duas coisas podem ser verdade, e vale cuidar de você nos dois momentos.\n\n"
                 "📌 Salve para ler antes da viagem.\n📤 Envie para quem vai voltar nas festas."
                 + FOOT_F + "#brasileirosnoexterior #voltaraobrasil #saudade #saudemental #psicologaonline")),
}
FL_SINGLE = {
    '2026-12-18-saudade-e-gratidao': dict(
        title='Você pode sentir **saudade e gratidão** ao mesmo tempo.',
        body='As duas coisas cabem no mesmo coração.',
        caption=("Você pode sentir saudade e gratidão ao mesmo tempo. 💜\n\n"
                 "Amar a vida que construiu e sentir falta de casa não é contradição. São duas verdades.\n\n"
                 "💬 O que você mais agradece e o que mais sente falta?"
                 + FOOT_F + "#brasileirosnoexterior #saudade #gratidao #saudemental #psicologaonline")),
    '2026-12-21-ano-nao-precisa-ser-perfeito': dict(
        title='O ano não precisa terminar **perfeito.**',
        body='Chegar até aqui já é um passo. Faça um balanço com gentileza.',
        caption=("O ano não precisa terminar perfeito para ter valido a pena. 💜\n\n"
                 "Faça um balanço com gentileza: o que você aprendeu, o que superou e o que quer cuidar melhor.\n\n"
                 "💬 Uma coisa que você fez por si neste ano?"
                 + FOOT_F + "#fimdeano #autocuidado #saudemental #balancodoano #psicologaonline")),
}

# ===================== ANDRÉ =====================
AN_FOOT = "\n\n➕ Follow for more Business Analysis tips.\n\n"
AN_POSTS = {
    '2026-12-17-elicitation-techniques': dict(
        slides=[
            dict(title='5 elicitation **techniques**', body='Pick the right one for the right moment.', swipe=True),
            dict(title='**Interviews**', body='One-to-one. Best for context, motivation and sensitive topics.'),
            dict(title='**Workshops**', body='Group sessions. Best to align stakeholders and resolve conflicts fast.'),
            dict(title='**Observation**', body='Watch the work as it is done. Reveals steps nobody mentions.'),
            dict(title='**Document analysis**', body='Read existing process docs, reports and tickets before asking questions.'),
            dict(title='**Tip:** combine two', body='Pair a technique that gathers opinions with one that shows reality.'),
        ],
        caption=("No single technique finds every requirement. 🔎\n\n"
                 "Interviews, workshops, observation and document analysis: each answers a different question.\n\n"
                 "💬 Which one do you use first?\n📌 Save this for your next discovery."
                 + AN_FOOT + "#BusinessAnalyst #Requirements #Elicitation #Agile #BusinessAnalysis")),
    '2026-12-19-functional-vs-non-functional': dict(
        slides=[
            dict(title='Functional vs **non-functional**', body='What the system does vs how well it does it.', swipe=True),
            dict(title='**Functional**', body='Behavior. "The user can reset a password by email."'),
            dict(title='**Non-functional**', body='Quality. "The page loads in under 2 seconds."'),
            dict(title='Common **NFR** types', bullets=['Performance', 'Security', 'Usability', 'Availability']),
            dict(title='Why it **matters**', body='Missing NFRs are discovered late, usually in production.'),
            dict(title='**Tip:** make them measurable', body='"Fast" is an opinion. "Under 2 seconds for 95% of requests" is testable.'),
        ],
        caption=("A feature that works but is slow, insecure or confusing is still a problem. ⚙️\n\n"
                 "Cover both: what the system does and how well it does it.\n\n"
                 "💬 What's the NFR people forget most?\n📌 Save this."
                 + AN_FOOT + "#BusinessAnalyst #NonFunctionalRequirements #Requirements #Agile #QA")),
    '2026-12-22-ba-year-end-retro': dict(
        slides=[
            dict(title='A year-end **retro** for BAs', body='Five questions to ask yourself.', swipe=True),
            dict(title='What did I **deliver?**', body='List the outcomes, not the meetings.'),
            dict(title='What **slowed** me down?', body='Unclear scope, late decisions, missing stakeholders. Name it.'),
            dict(title='What **worked?**', body='A template, a question, a ritual. Keep doing it.'),
            dict(title='What will I **learn** next?', body='Pick one skill or concept for the next quarter.'),
            dict(title='**Tip:** write it down', body='A short note now saves you at the next review.'),
        ],
        caption=("Before the year ends, run a small retro on your own work. 📝\n\n"
                 "Five honest questions can shape next year more than any resolution.\n\n"
                 "💬 What is your answer to the first one?\n📌 Save this for your year-end review."
                 + AN_FOOT + "#BusinessAnalyst #Retrospective #CareerGrowth #Agile #BusinessAnalysis")),
}
AN_SINGLE = {
    '2026-12-18-requirement-without-a-reason': dict(
        title='A requirement without a reason is **a guess.**',
        body='Always ask: what problem does this solve, and for whom?',
        caption=("A requirement without a reason is a guess. ✅\n\n"
                 "Ask what problem it solves and who it helps before you document it.\n\n"
                 "💬 What's your go-to \"why\" question?\n📌 Save this."
                 + AN_FOOT + "#BusinessAnalyst #Requirements #UserStories #Agile #BusinessAnalysis")),
    '2026-12-21-scope-creep': dict(
        title='Scope creep starts with a **"small" request.**',
        body='Log it, size it and decide it. Do not absorb it silently.',
        caption=("\"Can you just add this?\" is how scope creep starts. 🚧\n\n"
                 "Log the request, size it and let the right person decide.\n\n"
                 "💬 How do you handle \"small\" requests?\n📌 Save this."
                 + AN_FOOT + "#BusinessAnalyst #ScopeCreep #ProjectManagement #Agile #Requirements")),
}

# ===================== STORIES =====================
DAYS = ['2026-12-17', '2026-12-18', '2026-12-19', '2026-12-20', '2026-12-21', '2026-12-22', '2026-12-23']
FL_ST = {  # 3 por dia: 18h30, 19h30, 21h30
    '2026-12-17': [('NATAL LONGE', 'Natal longe de casa **pode pesar.**', 'Hoje às 10h30: carrossel para se preparar.'),
                   ('IDEIA', 'Combine **a chamada** da ceia hoje.', 'Horário marcado reduz a ansiedade.'),
                   ('BOA NOITE', 'Você não precisa dar conta de **tudo hoje.**', 'Respirar também é cuidar.')],
    '2026-12-18': [('REFLEXÃO', 'Saudade não é **fraqueza.**', 'É sinal de que você construiu vínculos.'),
                   ('PERGUNTA DO DIA', 'O que você mais **agradece** neste ano?', 'Pense nisso hoje à noite.'),
                   ('CUIDADO', 'Dormir bem também é **saúde mental.**', 'Desligue as telas 30 minutos antes.')],
    '2026-12-19': [('SEXTA', 'Ansiedade no fim de ano? **É comum.**', 'Hoje às 10h30: carrossel sobre isso.'),
                   ('LEMBRETE', 'Pedir ajuda é um ato de **coragem.**', None),
                   ('BOA NOITE', 'Descanse. **Amanhã é outro dia.**', None)],
    '2026-12-20': [('FIM DE SEMANA', 'Combine uma chamada com **quem você ama.**', 'Distância não precisa virar silêncio.'),
                   ('CUIDADO', 'Hoje, faça uma coisa **só para você.**', 'Pode ser pequena.'),
                   ('REFLEXÃO', 'Você também merece ser **cuidado(a).**', None)],
    '2026-12-21': [('BALANÇO', 'O ano **não precisa** terminar perfeito.', 'Hoje às 10h30: post sobre isso.'),
                   ('DOMINGO', 'Segunda pesa? **É comum.**', 'Crie um pequeno ritual para começar a semana.'),
                   ('BOA NOITE', 'Uma semana nova. **Um passo de cada vez.**', None)],
    '2026-12-22': [('VOLTA AO BRASIL', 'Vai voltar nas festas? **Alinhe as expectativas.**', 'Hoje às 10h30: carrossel sobre isso.'),
                   ('ACOLHIMENTO', 'Se a tristeza dura semanas, **vale buscar ajuda.**', 'Terapia online: link na bio.'),
                   ('BOA NOITE', 'Amanhã é véspera. **Respire.**', None)],
    '2026-12-23': [('VÉSPERA', 'A véspera pode **mexer** com a gente.', 'Respire fundo. Você não está sozinho(a).'),
                   ('IDEIA', 'Crie um **ritual seu** para a ceia.', 'Uma comida, uma música, uma chamada.'),
                   ('OBRIGADA', 'Obrigada por acompanhar o **ano.**', 'Cuide de você.')],
}
AN_ST = {  # 3 por dia: 18h, 19h, 21h
    '2026-12-17': [('BA TIP', 'Need requirements? **Mix two techniques.**', 'Today 8pm: new carousel.'),
                   ('QUESTION', "What's your **toughest** elicitation challenge?", 'Think about it tonight.'),
                   ('TIP', 'Write requirements a **tester can verify.**', None)],
    '2026-12-18': [('BA TIP', 'Ask **"why"** five times.', 'Find the real need behind the request.'),
                   ('QUICK TIP', 'Name tasks with **a verb.**', '"Review order", not "Order review".'),
                   ('TONIGHT 8PM', 'New post: **a requirement without a reason.**', None)],
    '2026-12-19': [('FRIDAY HUMOR', '"It\'s a **simple** change."', 'Narrator: it was not.'),
                   ('TODAY 8PM', 'New carousel: **functional vs non-functional.**', None),
                   ('WEEKEND READ', 'Reread one old requirement. **Is it still testable?**', None)],
    '2026-12-20': [('BA TIP', 'Write the **benefit** first.', 'As a user, I want X, so that Y.'),
                   ('LEARNING', 'Pick **one concept** to study this weekend.', 'BPMN, MoSCoW or user stories.'),
                   ('REMINDER', 'Rest is **part of the job** too.', None)],
    '2026-12-21': [('SCOPE', '"Can you **just** add this?"', 'Log it. Size it. Decide it.'),
                   ('PLAN', 'Plan your week: **three priorities,** not ten.', None),
                   ('TONIGHT 8PM', 'New post: **scope creep.**', None)],
    '2026-12-22': [('YEAR-END', 'Run a **small retro** on your own work.', 'Tonight 8pm: five questions.'),
                   ('BA TIP', 'Clarify **scope** before you estimate.', None),
                   ('REFLECTION', 'What did **you deliver** this year?', None)],
    '2026-12-23': [('THIS WEEK', 'Close the year with **one clear note** for the next one.', None),
                   ('QUESTION', 'What is the **one skill** you want to build next?', None),
                   ('THANK YOU', 'Thanks for following this year.', 'More BA tips soon.')],
}

FL_ST_FILES = ['h1830.jpg', 'h1930.jpg', 'h2130.jpg']
AN_ST_FILES = ['h18.jpg', 'h19.jpg', 'h21.jpg']


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text.rstrip() + '\n')


def main():
    for slug, p in FL_POSTS.items():
        n = len(p['slides'])
        for i, s in enumerate(p['slides'], 1):
            kind = 'light' if i % 2 == 1 else 'dark'
            im = flavia_slide(i, n, kind, s['title'], s.get('body'), s.get('bullets'), s.get('swipe', False), s.get('cta', False))
            save(im, os.path.join(POSTS, slug, 'slide%d.jpg' % i))
        write(os.path.join(POSTS, slug, 'caption.txt'), p['caption'])
    for slug, p in FL_SINGLE.items():
        im = flavia_slide(1, 1, 'dark', p['title'], p['body'], None, False, False, chip_text='SAÚDE MENTAL', single=True)
        save(im, os.path.join(POSTS, slug, 'slide1.jpg'))
        write(os.path.join(POSTS, slug, 'caption.txt'), p['caption'])
    for slug, p in AN_POSTS.items():
        n = len(p['slides'])
        for i, s in enumerate(p['slides'], 1):
            im = andre_slide(i, n, s['title'], s.get('body'), s.get('bullets'), s.get('swipe', False))
            save(im, os.path.join(POSTS, 'andre', slug, 'slide%d.jpg' % i))
        write(os.path.join(POSTS, 'andre', slug, 'caption.txt'), p['caption'])
    for slug, p in AN_SINGLE.items():
        im = andre_slide(1, 1, p['title'], p['body'], None, False, chip_text='AGILE', single=True)
        save(im, os.path.join(POSTS, 'andre', slug, 'slide1.jpg'))
        write(os.path.join(POSTS, 'andre', slug, 'caption.txt'), p['caption'])
    for day in DAYS:
        for i, (c, t, s) in enumerate(FL_ST[day]):
            save(flavia_story(c, t, s), os.path.join(POSTS, 'stories-flavia', day, FL_ST_FILES[i]))
        for i, (c, t, s) in enumerate(AN_ST[day]):
            save(andre_story(c, t, s), os.path.join(POSTS, 'andre', 'stories', day, AN_ST_FILES[i]))
    print('ok')


if __name__ == '__main__':
    main()
