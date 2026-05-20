(define pi 3.14)
(define (square x) (* x x))

(define (average x y)
  (/ (+ x y) 2))

(define (abs x)
  (if (< x 0)
    (- x)
    x))

(define (sqrt x)
  (define (good-enough? guess)
    (< (abs (- (square guess) x)) 0.001))
  (define (improve guess)
    (average guess (/ x guess)))
  (define (sqrt-iter guess)
    (if (good-enough? guess)
      guess
      (sqrt-iter (improve guess))))
  (sqrt-iter 1.0))

;;; non-empty subsets of integer list s that have an even sum
(define (even-subsets s)
  (if (null? s) nil
    (append (even-subsets (cdr s))
	    (subset-helper even? s))))

(define (odd-subsets s)
  (if (null? s) nil
    (append (odd-subsets (cdr s))
	    (subset-helper odd? s))))

(define (subset-helper f s)
  (append
    	(map (lambda (t) (cons (car s) t))
	     (if (f (car s))
	       (even-subsets (cdr s))
	       (odd-subsets (cdr s))))
	(if (f (car s)) (list (list (car s))) nil)))

;;; Scheme magical lists, generate something that will not be evaluated
;;; So finally the codes below give me an expression rather than a number
(define (fact n)
  (if (= n 0) 1 (list '* n (fact (- n 1)))))

;;; Quasiquote `, used for unquoted with ,
(define (make-add-procedure n) `(lambda (d) (+ d ,n)))
(define t (make-add-procedure 2))

;;; Scheme generates codes with codes  ->  I think it weird but straightforward
;;; I try to imitate the codes, and i try multiple times. And there are necessary
;;; components: outer (define) taking in parameters for constructing the inner ones;;; inner (define) is the target codes we need to create, has a pattern
;;; final execution(f ,initial-x...) -> without which t(below) can not be (eval t)

;;; (define t (sum-while 1 '(< x 10) 'x '(+ x 1)
;;; t
;;; (the target codes are displayed)
;;; (eval t)
;;; the codes get evaluated
(define (sum-while initial-x condition add-to-total update-x)
  ;     (sum-while 1         '(< x 10) 'x           '(+ x 1)
  `(begin
     (define (f x total)
       (if ,condition
	 (f ,update-x (+ total ,add-to-total))
	 total))
     (f ,initial-x 0)))


