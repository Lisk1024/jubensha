set -eu
p=evaluation/runs/internal01
test ! -e "$p/F0.sha256"
sha256sum "$p"/{approval.md,analyse.py,preflight.py,verify.py,campaign.md,profile.json,components.py,batch.py,roles_runner.py,receipts.py,run.py,schedule.json} docs/{MODULES,S7_PLAN,DELIVERY}.md evaluation/{module_audit.py,auto.sha256,astra.sha256,freeze.sha256,dispatch_auto.py,dispatch.py,roles.md,rubric.md,protocol.md,check.py,portability/replay.py} evaluation/runs/iteration-0?/S?.sha256 evaluation/runs/validation-02/V{3,4}/input.md evaluation/runs/repeat01/1{3,4}/record.json >"$p/F0.sha256"
