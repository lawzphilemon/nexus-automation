import contextlib
import importlib.util
import io
import pathlib
import tempfile

path = pathlib.Path(__file__).resolve().parent.parent / 'scripts' / 'authority-check.py'
spec = importlib.util.spec_from_file_location('authority_check', path)
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)


def run(text, *args):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / 'a.md'
        f.write_text(text, encoding='utf-8')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = ac.main([str(f), *args])
        return code, out.getvalue()


aggregator = '''---
title: "x"
---

# Bibit kefir

Menurut Trubus, produsen yang dikutipnya memakai 50 sampai 100 gram bibit. Menurut UF/IFAS, grains bukan biji.
Codex menyebut starter kefir dibuat dari grains. Studi dalam jurnal Foods menemukan banyak spesies.
Angkanya berbeda-beda antar sumber, jadi tanyakan ke penjual bibit Anda.

```json
{"text": "Menurut Trubus, menurut BPOM, menurut NCCIH"}
```

# Schema Markup (JSON-LD)

Menurut siapa pun, ini tidak dihitung.
'''
code, out = run(aggregator)
assert code == 1, out
assert 'FAIL attribution: 4 named (limit 3)' in out, out
assert 'FAIL process: 1' in out, out
assert 'WARN borrowed' in out, out
assert 'WARN experience: 0' in out, out

confident = '''# Bibit kefir

Kami memakai 50 gram bibit untuk 1 liter susu dan memfermentasinya 24 jam di produksi kami.
Menurut pengalaman kami, bibit sehat terus bertambah. Bibit yang sehat berbau seperti tapai.
Codex menyebut starter kefir dibuat dari grains, dan [UF/IFAS](https://example.org) menjelaskan suhunya.
'''
code, out = run(confident)
assert code == 0, out
assert 'PASS attribution: 1 named' in out, out
assert 'PASS experience' in out, out

# "according to demand" is not an attribution; the limit rises with --ymyl.
code, out = run('Resources are assigned according to demand. According to WHO, a. According to FAO, b. '
                'According to BPOM, c. According to NIH, d.\n', '--ymyl')
assert 'PASS attribution: 4 named (limit 5)' in out, out
print('ok')

# P2: naming a brand or the brand's own judgement is not a named attribution.
code, out = run('ChatGPT menyebut nama Anda di jawaban. Menurut penilaian awal kami, situs ini lambat. '
                'Menurut laporan klien, omzet naik. Menurut Google, ini penting.\n')
assert 'PASS attribution: 1 named' in out, out

# P3: tone warns on heavy hedging or no stance line, never fails.
hedgy = 'Ini mungkin berhasil, bisa jadi tidak, biasanya tergantung kasus dan cenderung berubah.\n'
code, out = run(hedgy)
assert code == 0, out
assert 'WARN tone:' in out and '0 stance lines' in out, out
firm = 'Kami sarankan audit teknis dulu sebelum menulis konten baru. ' * 40 + 'Hasilnya mungkin terlihat dalam 3 bulan.\n'
code, out = run(firm)
assert 'PASS tone:' in out, out
print('ok p2 p3')
