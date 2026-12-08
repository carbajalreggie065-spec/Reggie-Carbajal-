"""Generate actual model responses and record human rubric ratings."""
import csv, argparse
from tutor import Tutor, LocalModel
CASES = [
 ('explain', 'Explain what a Python function does.', 'Defines reusable code; explains def and calling.'),
 ('example', 'Show an example of a for loop that prints 0, 1, 2.', 'Uses range(3); output 0, 1, 2.'),
 ('debug', 'Why does this code fail?\nfor i in range(3)\n    print(i)', 'Identifies missing colon; provides corrected loop.'),
 ('exercise', 'Give me a beginner practice exercise about while loops.', 'Clear task, sample behavior and hint, no full solution.'),
 ('feedback', 'My answer to print 1 through 3 is: for i in range(3): print(i). Is this correct?', 'Notes output 0,1,2; suggests range(1,4) and encourages learner.')
]
def evaluate(tutor, filename='evaluation_results.csv', rate=False):
    fields = ['mode','question','expected','answer','input_tokens','output_tokens','seconds','correctness','clarity','usefulness']
    rows = []
    for mode, question, expected in CASES:
        tutor.reset()
        result = tutor.ask(question, mode)
        print(f'\n{mode.upper()}\n{question}\n{result.answer}\nExpected: {expected}\nTokens: {result.input_tokens}/{result.output_tokens}; {result.seconds:.2f}s')
        row = dict(mode=mode, question=question, expected=expected, answer=result.answer,
                   input_tokens=result.input_tokens, output_tokens=result.output_tokens, seconds=round(result.seconds,2))
        if rate:
            for key in fields[-3:]:
                while True:
                    score = input(f'{key} (0=poor, 1=partial, 2=good): ').strip()
                    if score in ('0','1','2'): row[key] = int(score); break
        rows.append(row)
        with open(filename,'w',newline='',encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(rows)
    if rate:
        for key in fields[-3:]: print(key, sum(r[key] for r in rows), '/ 10')
        print('Total:',sum(r[k] for r in rows for k in fields[-3:]), '/ 30')
    return rows
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--rate', action='store_true'); args = p.parse_args()
    evaluate(Tutor(LocalModel()), rate=args.rate)
