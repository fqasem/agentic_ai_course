from types import FunctionType


class _TestCase:
    def __init__(self):
        self.failed = False
        self.msg = ""
        self.want = None
        self.got = None


def _print_feedback(cases):
    failed_cases = [case for case in cases if case.failed]
    if not failed_cases:
        print("All tests passed.")
        return

    print(f"{len(failed_cases)} test(s) failed:")
    for index, case in enumerate(failed_cases, start=1):
        print(f"Test {index}: {case.msg}")
        if case.want is not None:
            print(f"  Expected: {case.want}")
        if case.got is not None:
            print(f"  Got: {case.got}")


# Neutral inputs
_DRAFT_IN = "x"  # for generate_draft
_DRAFT_TXT = "A" * 120  # a draft with length > 100
_FEEDBACK = "B" * 60  # arbitrary feedback


# =========================
# Test 1: generate_draft
# =========================
def test_generate_draft(learner_func):
    def g():
        function_name = "generate_draft"
        cases = []
        # Type check
        t = _TestCase()
        if not isinstance(learner_func, FunctionType):
            t.failed = True
            t.msg = f"{function_name} has incorrect type"
            t.want = FunctionType
            t.got = type(learner_func)
            return [t]
        # Call and error handling
        try:
            out = learner_func(_DRAFT_IN)
        except Exception as e:
            t = _TestCase()
            t.failed = True
            t.msg = f"{function_name} raised {type(e).__name__}: {e}"
            t.want = "no exception"
            t.got = str(e)
            return [t]
        # Must return str
        t = _TestCase()
        if not isinstance(out, str):
            t.failed = True
            t.msg = f"{function_name} must return a str"
            t.want = str
            t.got = type(out)
            return [t]

        # Length > 100
        t = _TestCase()
        if len(out) <= 100:
            t.failed = True
            t.msg = (
                f"{function_name} must return text with length > 100 (got {len(out)})"
            )
            t.want = "> 100 chars"
            t.got = len(out)
        cases.append(t)
        return cases

    cases = g()
    _print_feedback(cases)



# =========================
# Test 2: reflect_on_draft
# =========================
def test_reflect_on_draft(learner_func):
    def g():
        function_name = "reflect_on_draft"
        cases = []
        # Type check
        t = _TestCase()
        if not isinstance(learner_func, FunctionType):
            t.failed = True
            t.msg = f"{function_name} has incorrect type"
            t.want = FunctionType
            t.got = type(learner_func)
            return [t]
        # Call and error handling
        try:
            out = learner_func(_DRAFT_TXT)
        except Exception as e:
            t = _TestCase()
            t.failed = True
            t.msg = f"{function_name} raised {type(e).__name__}: {e}"
            t.want = "no exception"
            t.got = str(e)
            return [t]
        else:
            cases.append(t)
        # Must return str
        t = _TestCase()
        if not isinstance(out, str):
            t.failed = True
            t.msg = f"{function_name} must return a str"
            t.want = str
            t.got = type(out)
        else:
            cases.append(t)

        return cases

    cases = g()
    _print_feedback(cases)


# =========================
# Test 3: revise_draft
# =========================
def test_revise_draft(learner_func):
    def g():
        function_name = "revise_draft"
        cases = []
        # Type check
        t = _TestCase()
        if not isinstance(learner_func, FunctionType):
            t.failed = True
            t.msg = f"{function_name} has incorrect type"
            t.want = FunctionType
            t.got = type(learner_func)
            return [t]
        # Call and error handling
        try:
            out = learner_func(_DRAFT_TXT, _FEEDBACK)
        except Exception as e:
            t = _TestCase()
            t.failed = True
            t.msg = f"{function_name} raised {type(e).__name__}: {e}"
            t.want = "no exception"
            t.got = str(e)
            return [t]
        # Must return str
        t = _TestCase()
        if not isinstance(out, str):
            t.failed = True
            t.msg = f"{function_name} must return a str"
            t.want = str
            t.got = type(out)
            return [t]
        # Length > 100
        t = _TestCase()
        if len(out) <= 100:
            t.failed = True
            t.msg = (
                f"{function_name} must return text with length > 100 (got {len(out)})"
            )
            t.want = "> 100 chars"
            t.got = len(out)
        cases.append(t)

        return cases

    cases = g()
    _print_feedback(cases)
