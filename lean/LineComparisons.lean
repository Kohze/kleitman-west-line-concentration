import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LineComparisons

theorem monotoneDifference (E : ℕ → ℤ) (s m : ℕ)
    (h : ∀ a b, a+b ≤ s+m → E a + E b ≤ E (a+b)) :
    E m ≤ E (s+m)-E s := by linarith [h s m le_rfl]

theorem blocks (E : ℕ → ℤ) (N : ℕ) (h : ∀ a b, a+b ≤ N → E a + E b ≤ E (a+b))
    (h0 : 0 ≤ E 0) (U n : ℕ) (hs : n*U ≤ N) : (n : ℤ)*E U ≤ E (n*U) := by
  induction n with
  | zero => simpa using h0
  | succ n ih =>
    rw [Nat.succ_mul, Nat.cast_succ, add_mul, one_mul]
    rw [Nat.succ_mul] at hs
    linarith [h (n*U) U hs, ih (by omega)]

theorem starLower (E : ℕ → ℤ) (N : ℕ) (h : ∀ a b, a+b ≤ N → E a + E b ≤ E (a+b))
    (hp : ∀ n, 0 ≤ E n) (U n t : ℕ) (hs : n*U+t ≤ N) :
    (n : ℤ)*E U ≤ E (n*U+t) := by
  have hb := blocks E N h (hp 0) U n (by omega)
  linarith [h (n*U) t hs, hp t]

theorem deficit (j w m a x : ℤ)
    (hl : (j-1)*(w-j)*(m-a) ≤ x)
    (hu : x ≤ 2*j*(w-j)*m-(j-1)*(w-j)*(m-a)) :
    |j*(w-j)*m-x| ≤ (w-j)*m+(j-1)*(w-j)*a := by
  rw [abs_le]
  constructor <;> linarith

theorem complement (x y m D e : ℤ)
    (h : e ≤ y-x) (g : e ≤ (x+2*D*m)-y) :
    e ≤ y-x ∧ y-x ≤ 2*D*m-e := by omega

theorem coefficient (j a z I k A r : ℝ) :
    2*(k+1-r+I+(j+1)*a+z)+j*(k-A+z-a-j)
       -(2*(k+1-r)+j*(k-A-j))=(j+2)*(a+z)+2*I := by ring

theorem residualHole (j k t M : ℝ) :
    -2*(j+1)*k*t+2*M+(j+2)*k*t= -j*k*t+2*M := by ring

theorem residualSplit (j k t b M P : ℝ) :
    2*k*(t+b)+2*M+2*P-(j+2)*k*(t+b)=
       (-j*k*t+2*M)+(2*P-j*k*b) := by ring

theorem fixedExterior (b s u : ℤ) :
    b+(s-u)=s+b-u := by ring

theorem transportLoss (s q k : ℝ) :
    k*(s*q)=q*(k*s) := by ring

theorem squarePacking (a b c : ℝ) (ha : b ≤ a) (hc : 0 < c) :
    a^2+b^2 < (a+c)^2+(b-c)^2 := by
  nlinarith [mul_pos hc hc,mul_le_mul_of_nonneg_right ha hc.le]

theorem limitingPrice (x y j : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hj : 0 ≤ j) (h : (j+2)*(x+y) ≤ j*|y-x|) : x=0 ∧ y=0 := by
  rcases le_total x y with g | g
  · rw [abs_of_nonneg (sub_nonneg.mpr g)] at h
    constructor <;> nlinarith [mul_nonneg hj hx]
  · rw [abs_of_nonpos (sub_nonpos.mpr g)] at h
    constructor <;> nlinarith [mul_nonneg hj hy]

theorem pureBound (j b p : ℝ)
    (h : (j+2)*(1-b-p) ≤ j*(1-b+p)) : 1-b ≤ (j+1)*p := by
  linarith

theorem cap (j v p r : ℝ) (hv : 0 < v) (hj : 0 ≤ j)
    (h : 1-(1-v)^2 ≤ (j+1)*p) (hp : p ≤ r*v) :
    2-v ≤ (j+1)*r := by
  have h1 := mul_le_mul_of_nonneg_left hp (show 0 ≤ j+1 by linarith)
  apply le_of_mul_le_mul_right _ hv
  nlinarith

theorem finalGain (a c j : ℝ) :
    (j+2)*(a+c)-j*(a-c)=2*a+(2*j+2)*c := by ring

end LineComparisons

#print axioms LineComparisons.monotoneDifference
#print axioms LineComparisons.blocks
#print axioms LineComparisons.starLower
#print axioms LineComparisons.deficit
#print axioms LineComparisons.complement
#print axioms LineComparisons.coefficient
#print axioms LineComparisons.residualHole
#print axioms LineComparisons.residualSplit
#print axioms LineComparisons.fixedExterior
#print axioms LineComparisons.transportLoss
#print axioms LineComparisons.squarePacking
#print axioms LineComparisons.limitingPrice
#print axioms LineComparisons.pureBound
#print axioms LineComparisons.cap
#print axioms LineComparisons.finalGain
