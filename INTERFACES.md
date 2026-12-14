# Function interfaces / 函数接口

These are course-specific adapters, not original book signatures. Use the comments at the top of each problem's `solution.py` for the full contract and original problem link.

| ID | Directory | Signature |
|---|---|---|
| P01 | [P01_Word_Count](Chapter_01_Getting_Started/P01_Word_Count) | `word_count(text: str) -> int` |
| P02 | [P02_Cone_Volume](Chapter_01_Getting_Started/P02_Cone_Volume) | `cone_volume(radius: int, height: int) -> float` |
| P03 | [P03_Winning_Team](Chapter_02_Making_Decisions/P03_Winning_Team) | `winning_team(a3: int, a2: int, a1: int, b3: int, b2: int, b1: int) -> str` |
| P04 | [P04_Telemarketers](Chapter_02_Making_Decisions/P04_Telemarketers) | `telemarketers(a: int, b: int, c: int, d: int) -> str` |
| P05 | [P05_Three_Cups](Chapter_03_Definite_Loops/P05_Three_Cups) | `three_cups(swaps: str) -> int` |
| P06 | [P06_Occupied_Spaces](Chapter_03_Definite_Loops/P06_Occupied_Spaces) | `occupied_spaces(yesterday: str, today: str) -> int` |
| P07 | [P07_Data_Plan](Chapter_03_Definite_Loops/P07_Data_Plan) | `data_plan(monthly: int, usage: list[int]) -> int` |
| P08 | [P08_Slot_Machines](Chapter_04_Indefinite_Loops/P08_Slot_Machines) | `slot_machines(quarters: int, first: int, second: int, third: int) -> int` |
| P09 | [P09_Song_Playlist](Chapter_04_Indefinite_Loops/P09_Song_Playlist) | `song_playlist(presses: list[tuple[int, int]]) -> str` |
| P10 | [P10_Secret_Sentence](Chapter_04_Indefinite_Loops/P10_Secret_Sentence) | `secret_sentence(encoded: str) -> str` |
| P11 | [P11_Village_Neighborhood](Chapter_05_Lists/P11_Village_Neighborhood) | `village_neighborhood(positions: list[int]) -> float` |
| P12 | [P12_School_Trip](Chapter_05_Lists/P12_School_Trip) | `school_trip(cost: int, proportions: list[float], students: int) -> str` |
| P13 | [P13_Baker_Bonus](Chapter_05_Lists/P13_Baker_Bonus) | `baker_bonus(sales: list[list[int]]) -> int` |
| P14 | [P14_Card_Game](Chapter_06_Functions/P14_Card_Game) | `card_game(deck: list[str]) -> list[str]` |
| P15 | [P15_Action_Figures](Chapter_06_Functions/P15_Action_Figures) | `action_figures(boxes: list[list[int]]) -> str` |
| P16 | [P16_Essay_Formatting](Chapter_07_Files/P16_Essay_Formatting) | `essay_formatting(words: list[str], limit: int) -> list[str]` |
| P17 | [P17_Farm_Seeding](Chapter_07_Files/P17_Farm_Seeding) | `farm_seeding(n: int, edges: list[tuple[int, int]]) -> str` |
| P18 | [P18_Email_Addresses](Chapter_08_Sets_and_Dictionaries/P18_Email_Addresses) | `email_addresses(addresses: list[str]) -> int` |
| P19 | [P19_Common_Words](Chapter_08_Sets_and_Dictionaries/P19_Common_Words) | `common_words(words: list[str], k: int) -> list[str]` |
| P20 | [P20_Cities_and_States](Chapter_08_Sets_and_Dictionaries/P20_Cities_and_States) | `cities_and_states(cities: list[tuple[str, str]]) -> int` |
| P21 | [P21_Lifeguards](Chapter_09_Complete_Search/P21_Lifeguards) | `lifeguards(intervals: list[tuple[int, int]]) -> int` |
| P22 | [P22_Ski_Hills](Chapter_09_Complete_Search/P22_Ski_Hills) | `ski_hills(heights: list[int]) -> int` |
| P23 | [P23_Cow_Baseball](Chapter_09_Complete_Search/P23_Cow_Baseball) | `cow_baseball(positions: list[int]) -> int` |
| P24 | [P24_Longest_Scarf](Chapter_10_Big_O/P24_Longest_Scarf) | `longest_scarf(colors: list[int], requests: list[tuple[int, int]]) -> int` |
| P25 | [P25_Ribbon_Painting](Chapter_10_Big_O/P25_Ribbon_Painting) | `ribbon_painting(n: int, strokes: list[tuple[int, int]]) -> tuple[int, int]` |
| C01E01 | [C01E01_A_Spooky_Season](Chapter_01_Getting_Started/Exercises/C01E01_A_Spooky_Season) | `solve(data: str) -> str` |
| C01E02 | [C01E02_A_New_Hope](Chapter_01_Getting_Started/Exercises/C01E02_A_New_Hope) | `solve(data: str) -> str` |
| C01E03 | [C01E03_Next_in_Line](Chapter_01_Getting_Started/Exercises/C01E03_Next_in_Line) | `solve(data: str) -> str` |
| C01E04 | [C01E04_Hows_the_Weather](Chapter_01_Getting_Started/Exercises/C01E04_Hows_the_Weather) | `solve(data: str) -> str` |
| C01E05 | [C01E05_An_Honest_Days_Work](Chapter_01_Getting_Started/Exercises/C01E05_An_Honest_Days_Work) | `solve(data: str) -> str` |
| C02E01 | [C02E01_Canadian_Calorie_Counting](Chapter_02_Making_Decisions/Exercises/C02E01_Canadian_Calorie_Counting) | `solve(data: str) -> str` |
| C02E02 | [C02E02_Special_Day](Chapter_02_Making_Decisions/Exercises/C02E02_Special_Day) | `solve(data: str) -> str` |
| C02E03 | [C02E03_Happy_or_Sad](Chapter_02_Making_Decisions/Exercises/C02E03_Happy_or_Sad) | `solve(data: str) -> str` |
| C02E04 | [C02E04_CC_and_Cheese_kun](Chapter_02_Making_Decisions/Exercises/C02E04_CC_and_Cheese_kun) | `solve(data: str) -> str` |
| C02E05 | [C02E05_Who_is_in_the_Middle](Chapter_02_Making_Decisions/Exercises/C02E05_Who_is_in_the_Middle) | `solve(data: str) -> str` |
| C03E01 | [C03E01_Uncrackable](Chapter_03_Definite_Loops/Exercises/C03E01_Uncrackable) | `solve(data: str) -> str` |
| C03E02 | [C03E02_Magnus](Chapter_03_Definite_Loops/Exercises/C03E02_Magnus) | `solve(data: str) -> str` |
| C03E03 | [C03E03_English_or_French](Chapter_03_Definite_Loops/Exercises/C03E03_English_or_French) | `solve(data: str) -> str` |
| C03E04 | [C03E04_Multiple_Choice](Chapter_03_Definite_Loops/Exercises/C03E04_Multiple_Choice) | `solve(data: str) -> str` |
| C03E05 | [C03E05_Ljestvica](Chapter_03_Definite_Loops/Exercises/C03E05_Ljestvica) | `solve(data: str) -> str` |
| C03E06 | [C03E06_Rijeci](Chapter_03_Definite_Loops/Exercises/C03E06_Rijeci) | `solve(data: str) -> str` |
| C03E07 | [C03E07_Elder](Chapter_03_Definite_Loops/Exercises/C03E07_Elder) | `solve(data: str) -> str` |
| C04E01 | [C04E01_Epidemiology](Chapter_04_Indefinite_Loops/Exercises/C04E01_Epidemiology) | `solve(data: str) -> str` |
| C04E02 | [C04E02_Ptice](Chapter_04_Indefinite_Loops/Exercises/C04E02_Ptice) | `solve(data: str) -> str` |
| C04E03 | [C04E03_AmeriCanadian](Chapter_04_Indefinite_Loops/Exercises/C04E03_AmeriCanadian) | `solve(data: str) -> str` |
| C04E04 | [C04E04_Take_a_Number](Chapter_04_Indefinite_Loops/Exercises/C04E04_Take_a_Number) | `solve(data: str) -> str` |
| C04E05 | [C04E05_When_You_Eat_Your_Smarties](Chapter_04_Indefinite_Loops/Exercises/C04E05_When_You_Eat_Your_Smarties) | `solve(data: str) -> str` |
| C04E06 | [C04E06_Cold_Compress](Chapter_04_Indefinite_Loops/Exercises/C04E06_Cold_Compress) | `solve(data: str) -> str` |
| C05E01 | [C05E01_Deal_or_No_Deal_Calculator](Chapter_05_Lists/Exercises/C05E01_Deal_or_No_Deal_Calculator) | `solve(data: str) -> str` |
| C05E02 | [C05E02_Cezar](Chapter_05_Lists/Exercises/C05E02_Cezar) | `solve(data: str) -> str` |
| C05E03 | [C05E03_Preokret](Chapter_05_Lists/Exercises/C05E03_Preokret) | `solve(data: str) -> str` |
| C05E04 | [C05E04_Babbling_Brooks](Chapter_05_Lists/Exercises/C05E04_Babbling_Brooks) | `solve(data: str) -> str` |
| C05E05 | [C05E05_Willows_Wild_Ride](Chapter_05_Lists/Exercises/C05E05_Willows_Wild_Ride) | `solve(data: str) -> str` |
| C05E06 | [C05E06_Free_Shirts](Chapter_05_Lists/Exercises/C05E06_Free_Shirts) | `solve(data: str) -> str` |
| C05E07 | [C05E07_Tides](Chapter_05_Lists/Exercises/C05E07_Tides) | `solve(data: str) -> str` |
| C05E08 | [C05E08_Wesley_Plays_DDR](Chapter_05_Lists/Exercises/C05E08_Wesley_Plays_DDR) | `solve(data: str) -> str` |
| C05E09 | [C05E09_Rues_Rings](Chapter_05_Lists/Exercises/C05E09_Rues_Rings) | `solve(data: str) -> str` |
| C05E10 | [C05E10_Emacs](Chapter_05_Lists/Exercises/C05E10_Emacs) | `solve(data: str) -> str` |
| C05E11 | [C05E11_Crtanje](Chapter_05_Lists/Exercises/C05E11_Crtanje) | `solve(data: str) -> str` |
| C05E12 | [C05E12_Charlies_Crazy_Conquest](Chapter_05_Lists/Exercises/C05E12_Charlies_Crazy_Conquest) | `solve(data: str) -> str` |
| C06E01 | [C06E01_From_1987_to_2013](Chapter_06_Functions/Exercises/C06E01_From_1987_to_2013) | `solve(data: str) -> str` |
| C06E02 | [C06E02_Are_we_there_yet](Chapter_06_Functions/Exercises/C06E02_Are_we_there_yet) | `solve(data: str) -> str` |
| C06E03 | [C06E03_Decoding_DNA](Chapter_06_Functions/Exercises/C06E03_Decoding_DNA) | `solve(data: str) -> str` |
| C06E04 | [C06E04_Platforme](Chapter_06_Functions/Exercises/C06E04_Platforme) | `solve(data: str) -> str` |
| C06E05 | [C06E05_Misa](Chapter_06_Functions/Exercises/C06E05_Misa) | `solve(data: str) -> str` |
| C06E06 | [C06E06_Revisit_Preokret](Chapter_06_Functions/Exercises/C06E06_Revisit_Preokret) | `solve(data: str) -> str` |
| C06E07 | [C06E07_Revisit_Babbling_Brooks](Chapter_06_Functions/Exercises/C06E07_Revisit_Babbling_Brooks) | `solve(data: str) -> str` |
| C07E01 | [C07E01_Mixing_Milk](Chapter_07_Files/Exercises/C07E01_Mixing_Milk) | `solve(data: str) -> str` |
| C07E02 | [C07E02_Why_Did_the_Cow_Cross_the_Road](Chapter_07_Files/Exercises/C07E02_Why_Did_the_Cow_Cross_the_Road) | `solve(data: str) -> str` |
| C07E03 | [C07E03_The_Lost_Cow](Chapter_07_Files/Exercises/C07E03_The_Lost_Cow) | `solve(data: str) -> str` |
| C07E04 | [C07E04_Cow_Gymnastics](Chapter_07_Files/Exercises/C07E04_Cow_Gymnastics) | `solve(data: str) -> str` |
| C07E05 | [C07E05_Bovine_Genomics](Chapter_07_Files/Exercises/C07E05_Bovine_Genomics) | `solve(data: str) -> str` |
| C07E06 | [C07E06_Team_Tic_Tac_Toe](Chapter_07_Files/Exercises/C07E06_Team_Tic_Tac_Toe) | `solve(data: str) -> str` |
| C07E07 | [C07E07_Sleepy_Cow_Herding](Chapter_07_Files/Exercises/C07E07_Sleepy_Cow_Herding) | `solve(data: str) -> str` |
| C08E01 | [C08E01_Bard](Chapter_08_Sets_and_Dictionaries/Exercises/C08E01_Bard) | `solve(data: str) -> str` |
| C08E02 | [C08E02_Conspicuous_Cryptic_Checklist](Chapter_08_Sets_and_Dictionaries/Exercises/C08E02_Conspicuous_Cryptic_Checklist) | `solve(data: str) -> str` |
| C08E03 | [C08E03_Marko](Chapter_08_Sets_and_Dictionaries/Exercises/C08E03_Marko) | `solve(data: str) -> str` |
| C08E04 | [C08E04_Attack_of_the_CipherTexts](Chapter_08_Sets_and_Dictionaries/Exercises/C08E04_Attack_of_the_CipherTexts) | `solve(data: str) -> str` |
| C08E05 | [C08E05_Mode_Finding](Chapter_08_Sets_and_Dictionaries/Exercises/C08E05_Mode_Finding) | `solve(data: str) -> str` |
| C08E06 | [C08E06_Utrka](Chapter_08_Sets_and_Dictionaries/Exercises/C08E06_Utrka) | `solve(data: str) -> str` |
| C08E07 | [C08E07_ZigZag](Chapter_08_Sets_and_Dictionaries/Exercises/C08E07_ZigZag) | `solve(data: str) -> str` |
| C09E01 | [C09E01_Shell_Game](Chapter_09_Complete_Search/Exercises/C09E01_Shell_Game) | `solve(data: str) -> str` |
| C09E02 | [C09E02_Diamond_Collector](Chapter_09_Complete_Search/Exercises/C09E02_Diamond_Collector) | `solve(data: str) -> str` |
| C09E03 | [C09E03_Patkice](Chapter_09_Complete_Search/Exercises/C09E03_Patkice) | `solve(data: str) -> str` |
| C09E04 | [C09E04_Old_Fishin_Hole](Chapter_09_Complete_Search/Exercises/C09E04_Old_Fishin_Hole) | `solve(data: str) -> str` |
| C09E05 | [C09E05_Spindie](Chapter_09_Complete_Search/Exercises/C09E05_Spindie) | `solve(data: str) -> str` |
| C09E06 | [C09E06_SafeBreaker](Chapter_09_Complete_Search/Exercises/C09E06_SafeBreaker) | `solve(data: str) -> str` |
| C09E07 | [C09E07_Where_Am_I](Chapter_09_Complete_Search/Exercises/C09E07_Where_Am_I) | `solve(data: str) -> str` |
| C09E08 | [C09E08_Angry_Cows](Chapter_09_Complete_Search/Exercises/C09E08_Angry_Cows) | `solve(data: str) -> str` |
| C09E09 | [C09E09_Counting_Haybales](Chapter_09_Complete_Search/Exercises/C09E09_Counting_Haybales) | `solve(data: str) -> str` |
| C09E10 | [C09E10_Firefly](Chapter_09_Complete_Search/Exercises/C09E10_Firefly) | `solve(data: str) -> str` |
| C10E01 | [C10E01_Fujo_Neko](Chapter_10_Big_O/Exercises/C10E01_Fujo_Neko) | `solve(data: str) -> str` |
| C10E02 | [C10E02_Profesor](Chapter_10_Big_O/Exercises/C10E02_Profesor) | `solve(data: str) -> str` |
| C10E03 | [C10E03_Pod_starim_krovovima](Chapter_10_Big_O/Exercises/C10E03_Pod_starim_krovovima) | `solve(data: str) -> str` |
| C10E04 | [C10E04_Victors_Moral_Dilemma](Chapter_10_Big_O/Exercises/C10E04_Victors_Moral_Dilemma) | `solve(data: str) -> str` |
| C10E05 | [C10E05_Avocado_Trees](Chapter_10_Big_O/Exercises/C10E05_Avocado_Trees) | `solve(data: str) -> str` |
| C10E06 | [C10E06_Eko](Chapter_10_Big_O/Exercises/C10E06_Eko) | `solve(data: str) -> str` |
| C10E07 | [C10E07_Cheap_Christmas_Lights](Chapter_10_Big_O/Exercises/C10E07_Cheap_Christmas_Lights) | `solve(data: str) -> str` |
| C10E08 | [C10E08_Party_Lamps](Chapter_10_Big_O/Exercises/C10E08_Party_Lamps) | `solve(data: str) -> str` |

Every `solution.py` also contains `get_name() -> str`. Return a nonempty string literal, use an alias for public work, and retain the `# pragma: no cover` marker. Do not add identity tests to `test_manual.py`.

Every problem also requires an executable `if __name__ == "__main__":  # pragma: no cover` block for original judge input/output. `test_io.py` checks full-program behavior independently of function-level coverage. Use input/print or the specified files as appropriate.
