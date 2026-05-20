(define (over-or-under num1 num2) 
  (cond ((< num1 num2) -1)
	((= num1 num2) 0)
	(else 1)))

(define (make-adder num) 
  (lambda (inc) (+ num inc)))

(define (composed f g) 
  (lambda (x) (f (g x))))

(define (repeat f n) 
  ; Use the abstraction, just need to think of give what functions to composed
  ; And there is no need to think about what will be returned by the nested fuction
  ; Because composed says: you give me two function, and i compose them and returns
  (if (< n 1)
    (lambda (x) x)
    (composed f (repeat f (- n 1))))
)

(define (max a b)
  (if (> a b)
      a
      b))

(define (min a b)
  (if (> a b)
      b
      a))

(define (gcd a b) 
  (define max_n (max a b))
  (define min_n (min a b))
  (if (zero? (modulo max_n min_n))
      min_n
      (gcd min_n (modulo max_n min_n))))
