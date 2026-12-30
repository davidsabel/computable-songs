"""Show-Notes: Originalarbeiten und Quellen je Folge.
Alle DOI-Angaben (Autor, Titel, Zeitschrift, Band, Seiten, Jahr) am 30.12.2026 mit Crossref abgeglichen,
die übrigen Quellen im Netz geprüft. Schlüssel = Teil des Dateinamens der Folge."""
DOI = "https://doi.org/"
QUELLEN = {
"halting": [
 ("David Hilbert, Wilhelm Ackermann: Grundzüge der theoretischen Logik. Springer, Berlin 1928 (Formulierung des Entscheidungsproblems).", ""),
 ("Alan M. Turing: On Computable Numbers, with an Application to the Entscheidungsproblem. Proceedings of the London Mathematical Society s2-42(1), 230–265, 1937 (eingereicht 1936).", DOI + "10.1112/plms/s2-42.1.230"),
 ("Alonzo Church: An Unsolvable Problem of Elementary Number Theory. American Journal of Mathematics 58(2), 345–363, 1936.", DOI + "10.2307/2371045"),
 ("Peter W. Shor: Algorithms for quantum computation: discrete logarithms and factoring. Proc. 35th FOCS, 124–134, 1994.", DOI + "10.1109/SFCS.1994.365700"),
 ("Lov K. Grover: A fast quantum mechanical algorithm for database search. Proc. 28th STOC, 212–219, 1996.", DOI + "10.1145/237814.237866"),
],
"turing": [
 ("Alan M. Turing: On Computable Numbers, with an Application to the Entscheidungsproblem. Proceedings of the London Mathematical Society s2-42(1), 230–265, 1937 (eingereicht 1936).", DOI + "10.1112/plms/s2-42.1.230"),
 ("Alan M. Turing: Computing Machinery and Intelligence. Mind 59(236), 433–460, 1950.", DOI + "10.1093/mind/LIX.236.433"),
 ("Martin Gardner: Mathematical Games (Conways Spiel des Lebens). Scientific American 223(4), 120–123, Oktober 1970.", DOI + "10.1038/scientificamerican1070-120"),
 ("Stephen A. Cook: The complexity of theorem-proving procedures. Proc. 3rd STOC, 151–158, 1971.", DOI + "10.1145/800157.805047"),
],
"lambda": [
 ("Alonzo Church: An Unsolvable Problem of Elementary Number Theory. American Journal of Mathematics 58(2), 345–363, 1936.", DOI + "10.2307/2371045"),
 ("Alonzo Church, J. Barkley Rosser: Some properties of conversion. Transactions of the AMS 39(3), 472–482, 1936.", DOI + "10.1090/s0002-9947-1936-1501858-0"),
 ("Moses Schönfinkel: Über die Bausteine der mathematischen Logik. Mathematische Annalen 92(3–4), 305–316, 1924.", DOI + "10.1007/BF01448013"),
 ("John McCarthy: Recursive functions of symbolic expressions and their computation by machine, Part I. Communications of the ACM 3(4), 184–195, 1960.", DOI + "10.1145/367177.367199"),
 ("William A. Howard: The formulae-as-types notion of construction. In: To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism, Academic Press 1980, 479–490 (Manuskript von 1969).", ""),
],
"kontext": [
 ("James H. Morris: Lambda-Calculus Models of Programming Languages. Dissertation, MIT (Technischer Bericht MAC-TR-57, Dezember 1968; Katalog der Doktorarbeit: 1969).", "https://dspace.mit.edu/handle/1721.1/64850"),
 ("Gordon D. Plotkin: Call-by-name, call-by-value and the λ-calculus. Theoretical Computer Science 1(2), 125–159, 1975.", DOI + "10.1016/0304-3975(75)90017-1"),
],
"fp": [
 ("John McCarthy: Recursive functions of symbolic expressions and their computation by machine, Part I. Communications of the ACM 3(4), 184–195, 1960.", DOI + "10.1145/367177.367199"),
 ("Eugenio Moggi: Computational lambda-calculus and monads. Proc. 4th LICS, 14–23, 1989.", DOI + "10.1109/LICS.1989.39155"),
 ("Eugenio Moggi: Notions of computation and monads. Information and Computation 93(1), 55–92, 1991.", DOI + "10.1016/0890-5401(91)90052-4"),
 ("Philip Wadler: The essence of functional programming. Proc. 19th POPL, 1–14, 1992.", DOI + "10.1145/143165.143169"),
 ("Paul Hudak, John Hughes, Simon Peyton Jones, Philip Wadler: A history of Haskell: being lazy with class. Proc. HOPL III, 2007.", DOI + "10.1145/1238844.1238856"),
],
"pnp": [
 ("Michael Sipser: The history and status of the P versus NP question. Proc. 24th STOC, 603–618, 1992 (mit Gödels Brief an von Neumann von 1956).", DOI + "10.1145/129712.129771"),
 ("Stephen A. Cook: The complexity of theorem-proving procedures. Proc. 3rd STOC, 151–158, 1971.", DOI + "10.1145/800157.805047"),
 ("Leonid A. Levin: Universal sequential search problems. Problemy Peredachi Informatsii 9(3), 115–116, 1973 (russisch; engl. Übersetzung in Problems of Information Transmission 9(3), 265–266).", "https://www.mathnet.ru/eng/ppi914"),
 ("Richard M. Karp: Reducibility among Combinatorial Problems. In: Complexity of Computer Computations, Plenum 1972, 85–103.", DOI + "10.1007/978-1-4684-2001-2_9"),
 ("Clay Mathematics Institute: Millennium Prize Problems – P vs NP.", "https://www.claymath.org/millennium/p-vs-np/"),
],
"invariant": [
 ("Robert W. Floyd: Assigning meanings to programs. Proceedings of Symposia in Applied Mathematics 19, 19–32, 1967.", DOI + "10.1090/psapm/019/0235771"),
 ("C. A. R. Hoare: An axiomatic basis for computer programming. Communications of the ACM 12(10), 576–580, 1969.", DOI + "10.1145/363235.363259"),
 ("C. A. R. Hoare: Quicksort. The Computer Journal 5(1), 10–16, 1962.", DOI + "10.1093/comjnl/5.1.10"),
 ("Edsger W. Dijkstra: Notes on Structured Programming (EWD249), 1970.", "https://www.cs.utexas.edu/~EWD/transcriptions/EWD02xx/EWD249/EWD249.html"),
 ("Joshua Bloch: Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken. Google Research Blog, 2. Juni 2006.", "https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/"),
],
"recursion": [
 ("Donald E. Knuth: The Art of Computer Programming, Band 3: Sorting and Searching. Addison-Wesley (zu von Neumanns Mergesort von 1945).", ""),
 ("Édouard Lucas (als „N. Claus“): La Tour d'Hanoï, Spiel von 1883.", ""),
],
"goedel": [
 ("Kurt Gödel: Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I. Monatshefte für Mathematik und Physik 38, 173–198, 1931.", DOI + "10.1007/BF01700692"),
 ("Reuben L. Goodstein: On the restricted ordinal theorem. Journal of Symbolic Logic 9(2), 33–41, 1944.", DOI + "10.2307/2268019"),
 ("Laurie Kirby, Jeff Paris: Accessible Independence Results for Peano Arithmetic. Bulletin of the London Mathematical Society 14(4), 285–293, 1982.", DOI + "10.1112/blms/14.4.285"),
],
"garbage": [
 ("John McCarthy: Recursive functions of symbolic expressions and their computation by machine, Part I. Communications of the ACM 3(4), 184–195, 1960 (erste Beschreibung der automatischen Speicherbereinigung in Lisp).", DOI + "10.1145/367177.367199"),
 ("Python-Dokumentation: gc – Garbage Collector interface.", "https://docs.python.org/3/library/gc.html"),
],
"ki": [
 ("Alan M. Turing: Computing Machinery and Intelligence. Mind 59(236), 433–460, 1950.", DOI + "10.1093/mind/LIX.236.433"),
 ("John McCarthy, Marvin Minsky, Nathaniel Rochester, Claude Shannon: A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence, 31. August 1955. Nachdruck: AI Magazine 27(4), 12–14, 2006.", "https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html"),
 ("Henry G. Rice: Classes of recursively enumerable sets and their decision problems. Transactions of the AMS 74(2), 358–366, 1953.", DOI + "10.1090/s0002-9947-1953-0053041-6"),
 ("Urheberrechtsgesetz § 44b: Text und Data Mining (Nutzungsvorbehalt in maschinenlesbarer Form).", "https://www.gesetze-im-internet.de/urhg/__44b.html"),
 ("Verordnung (EU) 2024/1689 über künstliche Intelligenz (KI-Verordnung).", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
],
"hello": [
 ("Brian W. Kernighan: A Tutorial Introduction to the Language B. Bell Labs, Januar 1973 (erstes bekanntes „hello, world“).", "https://www.bell-labs.com/usr/dmr/www/btut.pdf"),
 ("Brian W. Kernighan, Dennis M. Ritchie: The C Programming Language. Prentice Hall 1978.", ""),
 ("Henry G. Rice: Classes of recursively enumerable sets and their decision problems. Transactions of the AMS 74(2), 358–366, 1953.", DOI + "10.1090/s0002-9947-1953-0053041-6"),
],
}
def quellen(datei):
    for k, v in QUELLEN.items():
        if f"_{k}" in datei: return v
    return []
