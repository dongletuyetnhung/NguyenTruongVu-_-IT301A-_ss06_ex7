import pytest
from gio_mon import Basket


def test_pop_cuoi_va_dau():
    cart = Basket(["A", "B", "C"])
    last_item = cart.pop()
    assert last_item == "C"
    assert cart.items() == ["A", "B"]
    assert len(cart) == 2

    first_item = cart.pop(0)
    assert first_item == "A"
    assert cart.items() == ["B"]
    assert len(cart) == 1


def test_pop_bo_tham_chieu_thua():
    cart = Basket(["A", "B", "C"])
    cart.pop(0)
    assert cart._data[cart._size] is None

    cart.pop()
    cart.pop()
    assert len(cart) == 0
    with pytest.raises(IndexError):
        cart.pop()


def test_remove_chi_xoa_lan_dau():
    cart = Basket(["Phở", "Trà", "Trà", "Chè"])
    cart.remove("Trà")
    assert cart.items() == ["Phở", "Trà", "Chè"]
    assert cart.checks == 2


def test_remove_khong_co():
    cart = Basket(["Phở"])
    with pytest.raises(ValueError, match="không tìm thấy món"):
        cart.remove("Cơm")
    assert cart.items() == ["Phở"]
    assert cart.checks == 1
    assert cart.moves == 0