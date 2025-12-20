**Wewnętrzny monolog Kacpra**  

— *„Słuchaj, znowu ten sam scenariusz, który pamiętam z kilku poprzednich incydentów: produkcja się wali, PM krzyczy, a my, jako zespół, stoimy przy naszym niepisanym kodeksie – nie robimy hotfixów w piątek po 17:00. Nie mogę pozwolić, żeby emocje wzięły górę nad rozsądkiem, więc najpierw muszę odetchnąć i przypomnieć sobie, dlaczego ta zasada istnieje. W czwartek wieczorem wypuszczenie nieprzetestowanego kodu jest jak gra w rosyjską ruletkę – ryzyko regresu rośnie wykładniczo, a konsekwencje widzą wszyscy, nie tylko my.”*  

— *„Pierwszy krok – zebrać fakty. Muszę jak najszybciej dowiedzieć się, co dokładnie zaiskało w produkcji. Czy to jedynie kosmetyczny błąd UI, który nie wpływa na przepływ danych, czy krytyczny problem, który powoduje utratę rekordów albo narusza SLA? Trzeba przejrzeć logi, alerty w monitoringu i ewentualne raporty od supportu. W razie wątpliwości, przedstawię to Adrianowi, żebyśmy mieli wspólną, obiektywną ocenę.”*  

— *„Druga sprawa – przemyśleć alternatywy. Zależnie od stopnia krytyczności, mamy kilka opcji:  
1️⃣ **Rolback** do ostatniej stabilnej wersji – najbezpieczniejszy ruch, jeżeli rollback jest szybki i nie wpłynie na klientów.  
2️⃣ **Feature flag** – tymczasowe wyłączenie nowej funkcjonalności, którą podejrzewamy o przyczynę błędu. To nie wymaga deployu kodu, a może natychmiast złagodzić problem.  
3️⃣ **Hotfix** przygotowany natychmiast, ale testowany w środowisku staging i wdrożony dopiero w poniedziałek rano, kiedy cała ekipa jest dostępna i możemy szybko reagować na ewentualne niepowodzenia.  
4️⃣ **Awaryjne wyłączenie usługi** (jeśli błąd jest naprawdę katastrofalny), z równoczesnym komunikacją do klientów i zespołów wsparcia.”*  

— *„Kolejny punkt – komunikacja z PM. Muszę wziąć głos, ale w sposób konstruktywny: ‘Rozumiemy presję i pilność sytuacji, ale wprowadzanie zmian w piątek po 17:00 niesie ze sobą wysokie ryzyko regresu, które może pogorszyć sytuację i wydłużyć przestój.’ Następnie przedstawię dwie lub trzy możliwe drogi działania, jasno wymieniając ryzyka i korzyści każdej z nich. To daje PM wrażenie, że nie uciekamy od problemu, a po prostu działamy zgodnie z najlepszymi praktykami.”*  

— *„Trzeba też zorganizować krótkie spotkanie – 15‑minutowy call jeszcze dzisiaj, aby przedyskutować plan. Zaproponuję konkretny termin i agendę:  
1. Szybka prezentacja przyczyn (logi, monitoring).  
2. Ocena krytyczności.  
3. Przegląd dostępnych opcji (rollback, flagi, hotfix w poniedziałek).  
4. Decyzja i przydzielenie zadań.”*  

— *„Jednocześnie muszę współpracować z Adrianem. On już zebrał wstępne informacje, a ja mogę podać techniczne szczegóły: które flagi możemy przełączyć, jak szybko zrobić rollback, które testy w stagingu musimy wykonać. Razem przygotujemy krótką checklistę:  
- Weryfikacja wersji produkcyjnej.  
- Przygotowanie skryptu rollbacku.  
- Konfiguracja tymczasowej flagi.  
- Testy regresyjne w stagingu (przynajmniej smoke testy).  
- Plan awaryjny w razie niepowodzenia wdrożenia.”*  

— *„W tle mam jeszcze Herflika. Wiecie, że on zawsze podsuwa 'szybkie rozwiązania' bez zrozumienia ryzyka. Muszę go trzymać z dala od tej dyskusji, bo jego wkład może jedynie wprowadzić zamieszanie. Lepiej, żeby przygotował coś przydatnego na później, kiedy sytuacja będzie już opanowana, a nie teraz, kiedy każdy ruch jest krytyczny.”*  

— *„Na koniec, po rozwiązaniu incydentu, musimy udokumentować całą przygodę: opis przyczyny, podjęte decyzje, dlaczego nie wdrożyliśmy hotfixu w piątek, jakie były konsekwencje (lub ich brak), oraz wnioski na przyszłość. To nie tylko transparentność wobec PM, ale i budowanie kultury, w której decyzje oparte są na danych, a nie na presji.”*  

— *„Podsumowując, mój plan: zachować spokój, zebrać twarde dane, zaproponować bezpieczne alternatywy, jasno przedstawić ryzyka PM‑owi, zorganizować krótkie spotkanie z Adrianem i zespołem, trzymać Herflika na dystansie i po incydencie udokumentować wszystko. W ten sposób chronimy zarówno system, jak i reputację zespołu.”*