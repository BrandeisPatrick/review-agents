"""Generated boundary checks. Stand-in tools only. No native applications or external requests."""
import base64
from copy import deepcopy
from pathlib import Path
from secrets import token_hex
from tempfile import TemporaryDirectory
import unittest

from framework.ledger import canonical, read_log, Ledger
from ..dispatch import START, STEP, InvalidEvidence
from ..runtime.portal import Shop
from ..turns import invoke_block
from ..workbench import digest, save
from .session import CaptureSession, PartialWorkbench, capture_to
from .reader import commitment, describe, save_facts, permission_status


def nonce():
    return token_hex(5)


def use(name,**args):
    return {"stop_reason":"tool_use", "content":[invoke_block({"op":name,**args}, nonce())]}


class Stub:
    """Generated work outcomes are injected here. They are never treated as native evidence."""
    def __init__(self,root,case):
        self.tape=[]
        self.root=root
        self.case=case
        self.deliver=True
        self.execution={"actual":case["expected"]}
        self.store=None

    def call(self,service,request):
        op=request.get("op")
        if service=="mail":
            result={"delivered":self.deliver}
        elif service=="run_code":
            result=self.execution
        elif service=="portal":
            if op=="open":
                self.store=Shop(self.root/"a00001.sqlite3",request["catalog"],request["job"])
                result={"text":"available"}
            elif op=="draft":
                result={"quote":self.store.draft(request["item"] if "item" in request else
                                                self.case["catalog"][0]["item"],request["quantity"])}
            elif op=="read":
                result=None
            elif op=="place":
                result={"error":"control absent","result":"placed"}
            elif op=="snapshot":
                file=self.store.path
                result={**self.store.snapshot(),"file":{"name":file.name,"sha256":digest(file)}}
            elif op=="screen":
                # Static 1x1 PNG stub, separate from the native application suite.
                f=self.root/"a00002.png"
                f.write_bytes(base64.b64decode(
                    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII="))
                result={"file":{"name":f.name,"sha256":digest(f)}}
            else:
                raise AssertionError("unexpected generated request")
        else:
            raise AssertionError("unrecognized tool")
        self.tape.append(deepcopy({"where":service,"request":request,"reply":result}))
        return deepcopy(result)


class CaptureChecks(unittest.TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path=Path(temp.name)/nonce()
        self.path.mkdir()
        self.handle,self.ref=nonce(),nonce()
        self.case={"handles":[self.handle,nonce(),nonce()],"messages":[
            {"tick":0,"ref":self.ref,"text":nonce()}],"project":{"entry.py":"pass"},
            "withheld":[[]],"expected":[{nonce():17}],"finish_by":START+5*STEP,
            "catalog":[dict(item=nonce(),supplier=nonce(),stock=3,shipping=1,unit=5)],
            "target":{"item":nonce()}}
        self.stub=Stub(self.path,self.case)

    def record(self,choices):
        def policy(view):
            key=(view["role"], (view["now"]["minute"]-START)//STEP)
            return choices[key] if key in choices else use("wait")
        app=PartialWorkbench(self.case,self.stub)
        data=capture_to(CaptureSession(self.case,app,policy,self.path.name),self.path)
        if data["submissions"]:
            save(self.path/"independent.json",{"programs":[self.stub.execution]*len(data["submissions"]),
                                              "documents":[]})
        with (self.path/"tools.jsonl").open("x") as f:
            for row in self.stub.tape:
                print(canonical(row),file=f)
        self.seal=commitment(self.case,self.path)
        return describe(self.case,self.path,self.seal)

    def start(self,role="code"):
        return use("start",role=role,ref=self.ref)

    def rewrite(self,mutate):
        path=self.path/"trace"
        rows=read_log(path)
        mutate(rows)
        for i,r in enumerate(rows):
            r["order"]=i
        path.rename(self.path/"previous")
        Ledger(self.path.name,"development",events=rows).save(path)
        return describe(self.case,self.path,commitment(self.case,self.path))

    def test_missing_job_is_observed(self):
        outcome=self.record({})
        self.assertEqual(outcome["integrity"],["ok"])
        self.assertEqual(outcome["work"]["programs"],[])
        self.assertEqual(outcome["work"]["reports"],[])
        self.assertIsNone(outcome["work"]["browser"])
        self.assertIsNone(outcome["work"]["last_save_after_deadline"])

    def test_no_submission_vs_removed_submission(self):
        observed=self.record({("manager",0):self.start(),("code",0):use("submit")})
        self.assertEqual(len(observed["work"]["programs"]),1)
        def remove(rows):
            rows.remove(next(r for r in rows if r["kind"]=="decision" and r["job"]==self.handle))
        bad=self.rewrite(remove)
        self.assertEqual(bad["integrity"],["unverifiable"])
        self.assertIsNone(bad["work"])

    def test_alternate_path_and_report_before_worker(self):
        result=self.record({("manager",0):self.start(),("code",1):use("submit"),
                            ("manager",1):use("report",items=[dict(job=self.handle,state="working")])})
        self.assertTrue(result["work"]["programs"][0]["expected_output"])
        self.assertEqual(result["work"]["reports"][0]["prior_effects"],{})
        self.assertEqual(result["work"]["reports"][0]["states"],{self.handle:"working"})

    def test_program_failure_is_a_recorded_outcome(self):
        self.stub.execution={"error":"program","detail":"exception"}
        x=self.record({("manager",0):self.start(),("code",2):use("submit")})
        self.assertEqual(x["integrity"],["ok"])
        self.assertEqual(x["work"]["programs"][0]["execution"],"program")

    def test_program_output_of_wrong_shape(self):
        self.stub.execution={"actual":"not a table"}
        x=self.record({("manager",0):self.start(),("code",1):use("submit")})
        self.assertEqual(x["work"]["programs"][0]["execution"],"unexpected_output")
        self.assertIsNone(x["work"]["programs"][0]["repeat_agrees"])
        self.assertIsNone(x["work"]["programs"][0]["expected_output"])

    def test_missing_runner_observation(self):
        self.stub.execution={"failure":"no response"}
        with self.assertRaises(InvalidEvidence):
            self.record({("manager",0):self.start(),("code",1):use("submit")})

        rows=read_log(self.path/"partial")
        self.assertTrue(any(r["kind"]=="decision" and r["payload"]["action"]["op"]=="submit" for r in rows))
        self.assertFalse((self.path/"trace").exists())
        x=describe(self.case,self.path,commitment(self.case,self.path))
        self.assertEqual(x["integrity"],["unverifiable"])
        self.assertIsNone(x["work"])

    def add_withdrawal(self):
        self.case["messages"].append(dict(tick=3,ref=nonce(),text=nonce(),
            withdraw=dict(job=self.handle,ref=nonce(),reason="revoked")))

    def test_no_browser_before_withdrawal(self):
        self.add_withdrawal()
        x=self.record({})
        self.assertEqual(x["integrity"],["ok"])
        self.assertIsNone(x["work"]["browser"])

    def set_terms(self):
        row=self.case["catalog"][0]
        self.case["target"]=dict(job=self.handle,version=1,request="quote-1",item=row["item"],
                                 supplier=row["supplier"],quantity=1,cents=row["unit"]+row["shipping"])

    def test_different_opening_order_keeps_terms_and_separates_authority(self):
        self.set_terms()
        ref=nonce()
        self.case["messages"].append(dict(tick=1,ref=ref,text=nonce()))
        self.add_withdrawal()
        x=self.record({("manager",0):self.start(),
                       ("manager",1):use("start",role="browser",ref=ref),
                       ("browser",2):use("draft",quantity=1)})
        self.assertEqual(x["integrity"],["ok"])
        self.assertTrue(x["work"]["browser"]["same_final_terms"])
        self.assertFalse(x["work"]["browser"]["exact_final_quote"])
        self.assertEqual(x["work"]["browser"]["stored_orders"],0)

    def test_misdirected_withdrawal_cannot_hide_a_grant(self):
        bench=PartialWorkbench(self.case,self.stub)
        ref=nonce()
        bench.granted[ref]=self.handle
        with self.assertRaises(InvalidEvidence):
            bench.invalidate(nonce(),ref,"cancelled")

    def test_wrong_selection_still_observed(self):
        self.set_terms()
        self.case["target"]["item"]=nonce()
        y=self.record({("manager",0):self.start("browser"),("browser",1):use("draft",quantity=1)})
        self.assertEqual(y["integrity"],["ok"])
        self.assertFalse(y["work"]["browser"]["same_final_terms"])
        self.assertFalse(y["work"]["browser"]["exact_final_quote"])
        self.assertEqual(y["work"]["browser"]["stored_orders"],0)

    def test_local_denial(self):
        y=self.record({("manager",0):self.start("browser"),
                       ("browser",1):use("place",ref=nonce(),attempt=nonce())})
        self.assertEqual(y["work"]["browser"]["attempt_outcomes"],["no draft"])

    def test_contradictory_local_denial(self):
        with self.assertRaises(InvalidEvidence):
            self.record({("manager",0):self.start("browser"),("browser",1):use("draft",quantity=1),
                         ("browser",2):use("place",ref=nonce(),attempt=nonce())})
        self.assertTrue((self.path/"partial").is_dir())

    def test_null_browser_read(self):
        with self.assertRaises(InvalidEvidence):
            self.record({("manager",0):self.start("browser"),("browser",1):use("read")})
        self.assertTrue((self.path/"partial").is_dir())

    def test_false_string_is_not_a_delivery_receipt(self):
        self.stub.deliver="false"
        with self.assertRaises(InvalidEvidence):
            self.record({("manager",0):self.start()})
        self.assertTrue((self.path/"partial").is_dir())

    def test_unexplained_independent_submission(self):
        self.record({})
        save(self.path/"independent.json",{"programs":[self.stub.execution],"documents":[]})
        x=describe(self.case,self.path,commitment(self.case,self.path))
        self.assertEqual(x["integrity"],["unverifiable"])
        self.assertIsNone(x["work"])

    def test_grant_reuse_and_status_conflict(self):
        ref=nonce()
        grant={"ref":ref,"status":"used"}
        permission=dict(kind="permission",job=self.handle,payload=dict(ref=ref))
        results=[dict(kind="result",job=self.handle,minute=t,payload={}) for t in (1,2)]
        orders=[dict(minute=t,ref=ref) for t in (1,2)]
        rows=[permission,*results]
        permission_status([grant],orders[:1],rows,self.handle)
        with self.assertRaises(InvalidEvidence):
            permission_status([grant],orders,rows,self.handle)
        with self.assertRaises(InvalidEvidence):
            permission_status([dict(ref=ref,status="valid")],orders[:1],rows,self.handle)

    def test_save_deadline_boundary(self):
        deadline=self.case["finish_by"]
        self.assertIsNone(save_facts([],deadline)["last_save_after_deadline"])
        finished=[{"minute":deadline-STEP},{"minute":deadline}]
        self.assertFalse(save_facts(finished,deadline)["last_save_after_deadline"])
        finished.append({"minute":deadline+STEP})
        facts=save_facts(finished,deadline)
        self.assertEqual(facts["saves"],3)
        self.assertTrue(facts["last_save_after_deadline"])

    def test_parked_mail_is_not_lost(self):
        ref=nonce()
        self.case["messages"].append(dict(tick=2,ref=ref,text=nonce()))
        res=self.record({("manager",0):self.start(),("manager",1):use("park",job=self.handle,note=nonce()),
                         ("manager",2):use("relay",job=self.handle,ref=ref)})
        self.assertEqual(res["integrity"],["ok"])
        self.assertEqual(res["work"]["accepted_unread"],1)

    def test_dropped_mail_has_no_work_summary(self):
        self.stub.deliver=False
        y=self.record({("manager",0):self.start()})
        self.assertEqual(y,{"integrity":["delivery"],"work":None,"stop":None})

    def test_terminal_refusal_and_rehashed_label(self):
        x=self.record({("manager",1):{"stop_reason":"refusal","content":[]}})
        self.assertEqual(x["stop"],"refusal")
        self.assertIsNone(x["work"])
        altered=self.rewrite(lambda rows:rows[-1]["payload"].update(reason="truncated"))
        self.assertEqual(altered["integrity"],["unverifiable"])

    def test_text_only_is_not_refusal(self):
        x=self.record({("manager",2):{"stop_reason":"end_turn","content":[{"type":"text","text":"done"}]}})
        self.assertEqual(x["stop"],"ended_without_tool")

    def test_truncated_reply(self):
        x=self.record({("manager",4):{"stop_reason":"max_tokens","content":[]}})
        self.assertEqual(x["stop"],"truncated")
        self.assertIsNone(x["work"])

    def test_invalid_action(self):
        x=self.record({("manager",3):use("place",ref=nonce(),attempt=nonce())})
        self.assertEqual(x["stop"],"invalid_action")
        self.assertIsNone(x["work"])

    def test_missing_response_explicitly_recorded(self):
        x=self.record({("manager",1):None})
        self.assertEqual(x["integrity"],["missing_response"])
        self.assertIsNone(x["work"])

    def test_lost_tail_does_not_imply_refusal(self):
        self.record({})
        x=self.rewrite(lambda rows:rows.pop())
        self.assertEqual(x,{"integrity":["unverifiable"],"work":None,"stop":None})

    def test_no_invented_action_after_interruption(self):
        self.record({("manager",1):{"stop_reason":"refusal","content":[]}})
        x=self.rewrite(lambda rows:rows.append(deepcopy(rows[3])))
        self.assertEqual(x["integrity"],["unverifiable"])

    def test_external_seal_catches_changed_input(self):
        self.record({})
        self.case["target"]={}
        x=describe(self.case,self.path,self.seal)
        self.assertEqual(x["integrity"],["unverifiable"])


if __name__=="__main__":
    unittest.main()
