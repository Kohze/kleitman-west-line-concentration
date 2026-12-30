import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Saturation

-- Absorb the lower-order errors after division by q.
theorem deficit (c t A e : ℝ) (ht : 0 ≤ t) (he : e ≤ c)
    (h : 2*c*t ≤ A+e*t) : c*t ≤ A := by
  linarith [mul_le_mul_of_nonneg_right he ht]

theorem between (j a : ℝ) (h : 0 < 1-a)
    (cmp : 2*(j+2)*a*(1-a) ≤ 2*j*(1-a)) : (j+2)*a ≤ j := by
  by_contra bad
  have hbad := lt_of_not_ge bad
  linarith [mul_pos (sub_pos.mpr hbad) h]

theorem otherEnd (j a : ℝ) (h : (j+2)*(1-a) ≤ j) :
    2 ≤ (j+2)*a := by linarith

theorem coefficient (j a : ℝ)
    (hl : 2 ≤ (j+2)*a) (hu : (j+2)*a ≤ j) :
    (j+2)*(a^2+(j+1)*(1-a)^2-1) ≤ j*(j-2) := by
  have hr : 0 ≤ 2*j-(j+2)*a := by linarith
  linarith [mul_nonneg (sub_nonneg.mpr hl) hr]

theorem capBound (j x a : ℝ) (hj : 0 < j)
    (hl : 2 ≤ (j+2)*a) (hu : (j+2)*a ≤ j)
    (cmp : (j+x)^2 ≤ a^2*x^2+(j+1)*(j+(1-a)^2*x^2)) :
    4*x^2 ≤ (j+2)*(1-x)^2 := by
  have h := mul_le_mul_of_nonneg_right (coefficient j a hl hu) (sq_nonneg x)
  have hc := mul_le_mul_of_nonneg_left cmp (show 0 ≤ j+2 by linarith)
  by_contra bad
  have hbad := lt_of_not_ge bad
  linarith [mul_pos hj (sub_pos.mpr hbad)]

#print axioms deficit
#print axioms between
#print axioms otherEnd
#print axioms coefficient
#print axioms capBound

end Saturation
