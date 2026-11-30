# -*- coding: utf-8 -*-
"""Shared loader for the needhelp check scripts of vectors_complex / matrix_inverse / determinants."""
import json, pathlib, subprocess

APP = pathlib.Path(__file__).resolve().parents[3]
NODE = r"""
const fs=require('fs'),vm=require('vm'),path=require('path');
const dir=process.argv[process.argv.length-1]; const out={};
for(const f of fs.readdirSync(dir).filter(n=>n.endsWith('.js')).sort()){
  let got=null; const sb={}; sb.window=sb; sb.COURSE_LEVEL=(c,l)=>{got=l};
  vm.createContext(sb); vm.runInContext(fs.readFileSync(path.join(dir,f),'utf8'),sb);
  out[got.id]=got;
}
process.stdout.write(JSON.stringify(out));
"""


class Course:
    def __init__(self, cid):
        raw = subprocess.run(["node", "-e", NODE, str(APP / "courses" / cid)], capture_output=True, check=True).stdout
        self.levels = json.loads(raw.decode("utf8"))
        self.q = {}
        self.bank_ids = []
        for lid, lv in self.levels.items():
            for q in lv["questions"]:
                if "bankId" in q:
                    self.bank_ids.append(q["bankId"])
                else:
                    key = lid + "/" + q["id"]
                    self.q[q["id"] if q["id"].startswith(lid) else key] = q
        self.checked = set()
        self.n = 0

    def ok(self, cond, msg):
        self.n += 1
        assert cond, "FAILED: " + msg

    def numeric(self, qid, value):
        s = self.q[qid]["step"]
        self.ok(s["type"] == "numeric", qid + " type")
        self.ok(abs(float(value) - s["answer"]) <= (s.get("tol") or 0) + 1e-9, f"{qid}: stored {s['answer']} vs computed {float(value)}")
        self.checked.add(qid)

    def mcq(self, qid, spec):
        """spec: {optionId: (substring of the option value, bool truth computed here)}; exactly one true = correctId"""
        q = self.q[qid]
        self.ok(sorted(o["id"] for o in q["options"]) == sorted(spec), qid + " option ids")
        true = [k for k, (_, t) in spec.items() if t]
        self.ok(len(true) == 1, f"{qid}: exactly one option must be true, got {true}")
        for o in q["options"]:
            self.ok(spec[o["id"]][0] in o["value"], f"{qid} option {o['id']} text")
        self.ok(q["correctId"] == true[0], f"{qid}: correctId {q['correctId']} vs {true[0]}")
        self.checked.add(qid)

    def done(self, name):
        missing = set(self.q) - self.checked
        assert not missing, f"unchecked questions: {sorted(missing)}"
        bank = {x["id"]: x for x in json.load(open(APP / "questions.json", encoding="utf8"))["questions"]}
        for b in self.bank_ids:
            self.ok(b in bank, "bankId in bank " + b)
        print(f"{name}: {self.n} checks ok, {len(self.q)} authored questions, {len(self.bank_ids)} bankIds")
