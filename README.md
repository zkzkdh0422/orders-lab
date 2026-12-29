# Orders Lab

주문 데이터를 살펴보고 결제된 주문 수와 결제 금액 합계를 계산하는 분석 프로젝트입니다.

## 구성

- `analysis.py`: 주문 CSV를 읽어 `status`가 `paid`인 주문 수와 `amount` 합계를 출력합니다.
- `data/orders.csv`: 분석에 사용하는 예제 주문 데이터입니다.
- `requirements.txt`: Python 분석 패키지 목록입니다.

## 데이터 형식

`data/orders.csv`에는 다음 컬럼이 필요합니다.

| 컬럼 | 설명 |
| --- | --- |
| `order_id` | 주문 식별자 |
| `status` | 주문 상태. 현재 분석 코드는 `paid` 주문만 집계합니다. |
| `amount` | 주문 금액 |

## 실행

프로젝트 루트에서 의존성을 설치한 뒤 실행합니다.

```bash
python -m pip install -r requirements.txt
python analysis.py
```

실행 결과에는 결제 주문 수와 결제 주문 금액 합계가 출력됩니다.
