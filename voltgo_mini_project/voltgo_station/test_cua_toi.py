from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()
    try:
        q.dequeue()
        assert False
    except IndexError as e:
        assert str(e) == 'hàng đợi rỗng'
    assert q.size() == 0


def test_queue_them_lai():
    q = LinkedQueue()
    q.enqueue('A')
    assert q.dequeue() == 'A'
    assert q.head is None and q.tail is None
    q.enqueue('B')
    assert q.peek() == 'B' and q.size() == 1


def test_queue_roi_hang():
    q = LinkedQueue()
    for x in ['A', 'B', 'A', 'C']:
        q.enqueue(x)
    assert q.roi_hang('A') and q.to_list() == ['B', 'A', 'C']
    assert q.roi_hang('C') and q.tail.value == 'A'
    assert not q.roi_hang('D')
    assert q.roi_hang('B') and q.roi_hang('A')
    assert q.head is None and q.tail is None and q.size() == 0


def test_stack_rong():
    s = LinkedStack()
    for f in [s.pop, s.peek]:
        try:
            f()
            assert False
        except IndexError as e:
            assert str(e) == 'ngăn xếp rỗng'


def test_stack_clear():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    assert s.pop() == 2
    s.clear()
    assert s.is_empty() and s.size() == 0
    s.push(3)
    assert s.pop() == 3 and s.size() == 0


def test_lich_vi_tri():
    l = LichSac()
    for x in ['A', 'B', 'C']:
        l.dat_lich(x)
    assert l.huy_lich('B')
    assert l.hoan_tac() == 'B' and l.ds_lich == ['A', 'B', 'C']
    assert l.lam_lai() == 'B' and l.ds_lich == ['A', 'C']


def test_lich_thao_tac_moi():
    l = LichSac()
    assert l.hoan_tac() is None and l.lam_lai() is None
    l.dat_lich('A')
    l.dat_lich('B')
    l.hoan_tac()
    assert not l.huy_lich('C')
    try:
        l.dat_lich('A')
        assert False
    except ValueError as e:
        assert str(e) == 'Xe đã có lịch sạc'
    assert l.lam_lai() == 'B'
    l.hoan_tac()
    l.dat_lich('C')
    assert l.lam_lai() is None and l.ds_lich == ['A', 'C']
