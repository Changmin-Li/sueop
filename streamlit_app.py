import streamlit as st


st.set_page_config(
    page_title="행렬 탐험실",
    page_icon="🧮",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background: #f7f8fc; }
    .hero {
        padding: 1.6rem 1.8rem; border-radius: 20px; margin: .4rem 0 1.4rem;
        color: white; background: linear-gradient(120deg, #253b80, #5878dc);
    }
    .hero h1 { margin: 0 0 .35rem; font-size: 2rem; }
    .hero p { margin: 0; color: #e4eaff; font-size: 1.02rem; }
    .matrix-card {
        background: white; border: 1px solid #e6e9f2; border-radius: 16px;
        padding: 1rem 1.2rem 1.2rem; box-shadow: 0 4px 14px #253b800d;
    }
    .matrix-title { color: #34446f; font-size: 1rem; font-weight: 700; margin-bottom: .8rem; }
    table.matrix { border-collapse: separate; border-spacing: 5px; margin: 0 auto; }
    .matrix td, .matrix th {
        min-width: 46px; height: 40px; text-align: center; padding: 4px 8px;
        border-radius: 8px; color: #28334f; background: #f0f3fa;
        font-variant-numeric: tabular-nums;
    }
    .matrix th { background: transparent; color: #929ab0; font-size: .75rem; font-weight: 500; }
    .matrix td.selected-row { background: #dce8ff; color: #254da4; font-weight: 700; }
    .matrix td.selected-col { background: #ffedc7; color: #8a5a00; font-weight: 700; }
    .matrix td.selected-cell { background: #d9f3e7; color: #17643e; font-weight: 800; }
    .equation-card {
        padding: 1.1rem 1.25rem; border-radius: 14px; background: #fff;
        border: 1px solid #e6e9f2; line-height: 2.3; overflow-x: auto;
    }
    .term {
        display: inline-block; white-space: nowrap; padding: .12rem .45rem;
        margin: .1rem .08rem; border-radius: 7px; background: #f0f3fa;
        color: #34446f; font-weight: 650;
    }
    .term strong { color: #5571c9; }
    .result-number { color: #17643e; font-size: 1.3rem; font-weight: 800; }
    .hint { color: #66718d; font-size: .93rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


def matrix_editor(name: str, rows: int, cols: int) -> list[list[float]]:
    """Render editable matrix entries and return their current values."""
    values = []
    for row in range(rows):
        columns = st.columns(cols)
        current_row = []
        for col, column in enumerate(columns):
            default_value = row * cols + col + 1 + (4 if name == "B" else 0)
            with column:
                current_row.append(
                    st.number_input(
                        f"{name}₍{row + 1},{col + 1}₎",
                        value=float(default_value),
                        step=1.0,
                        format="%.2f",
                        key=f"matrix_{name}_{row}_{col}",
                        label_visibility="visible",
                    )
                )
        values.append(current_row)
    return values


def render_matrix(
    name: str,
    matrix: list[list[float]],
    highlight_row: int | None = None,
    highlight_col: int | None = None,
    highlight_cell: tuple[int, int] | None = None,
) -> None:
    """Display a matrix as a compact, optionally highlighted table."""
    rows, cols = len(matrix), len(matrix[0])
    html = ['<div class="matrix-card">', f'<div class="matrix-title">{name}</div>']
    html.append('<table class="matrix"><thead><tr><th></th>')
    html.extend(f"<th>{col + 1}</th>" for col in range(cols))
    html.append("</tr></thead><tbody>")
    for row, values in enumerate(matrix):
        html.append(f"<tr><th>{row + 1}</th>")
        for col, value in enumerate(values):
            classes = []
            if highlight_row == row:
                classes.append("selected-row")
            if highlight_col == col:
                classes.append("selected-col")
            if highlight_cell == (row, col):
                classes = ["selected-cell"]
            class_attr = f' class="{" ".join(classes)}"' if classes else ""
            html.append(f"<td{class_attr}>{value:g}</td>")
        html.append("</tr>")
    html.append("</tbody></table></div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def format_number(value: float) -> str:
    return f"{value:g}"


st.markdown(
    """
    <div class="hero">
      <h1>🧮 행렬 탐험실</h1>
      <p>숫자를 바꾸고 결과를 관찰하며, 행렬 연산이 어떻게 만들어지는지 직접 탐험해 보세요.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("연산 설정")
    operation = st.radio(
        "어떤 연산을 해볼까요?",
        ["덧셈", "뺄셈", "실수배", "곱셈"],
        index=3,
    )
    st.divider()
    st.subheader("행렬 크기")
    rows_a = st.number_input("A의 행 수", min_value=1, max_value=4, value=2, step=1)
    cols_a = st.number_input("A의 열 수", min_value=1, max_value=4, value=2, step=1)
    if operation == "곱셈":
        cols_b = st.number_input("B의 열 수", min_value=1, max_value=4, value=2, step=1)
        st.caption(f"A는 {rows_a}×{cols_a}, B는 {cols_a}×{cols_b}입니다.")
    else:
        cols_b = cols_a
        st.caption(f"A와 B의 크기는 모두 {rows_a}×{cols_a}입니다.")

rows_a, cols_a, cols_b = int(rows_a), int(cols_a), int(cols_b)
rows_b = cols_a if operation == "곱셈" else rows_a

if operation == "곱셈":
    st.markdown(
        '<p class="hint">곱셈 규칙: 앞 행렬의 열 수와 뒤 행렬의 행 수가 같아야 합니다. '
        f'현재는 ({rows_a}×{cols_a}) · ({rows_b}×{cols_b})입니다.</p>',
        unsafe_allow_html=True,
    )

matrix_columns = st.columns(2 if operation != "실수배" else 1, gap="large")
with matrix_columns[0]:
    st.subheader("행렬 A")
    matrix_a = matrix_editor("A", rows_a, cols_a)

matrix_b = None
if operation != "실수배":
    with matrix_columns[1]:
        st.subheader("행렬 B")
        matrix_b = matrix_editor("B", rows_b, cols_b)

st.divider()

if operation == "덧셈":
    result = [
        [matrix_a[row][col] + matrix_b[row][col] for col in range(cols_a)]
        for row in range(rows_a)
    ]
    st.subheader("A + B")
    st.markdown(
        '<p class="hint">같은 위치에 있는 두 원소끼리 더합니다. '
        '예를 들어 결과의 (i, j) 원소는 Aᵢⱼ + Bᵢⱼ입니다.</p>',
        unsafe_allow_html=True,
    )
    result_columns = st.columns(3)
    for column, (name, matrix) in zip(
        result_columns, [("행렬 A", matrix_a), ("행렬 B", matrix_b), ("합 A + B", result)]
    ):
        with column:
            render_matrix(name, matrix)

elif operation == "뺄셈":
    result = [
        [matrix_a[row][col] - matrix_b[row][col] for col in range(cols_a)]
        for row in range(rows_a)
    ]
    st.subheader("A − B")
    st.markdown(
        '<p class="hint">같은 위치에 있는 원소끼리 빼며, 결과의 (i, j) 원소는 Aᵢⱼ − Bᵢⱼ입니다.</p>',
        unsafe_allow_html=True,
    )
    result_columns = st.columns(3)
    for column, (name, matrix) in zip(
        result_columns, [("행렬 A", matrix_a), ("행렬 B", matrix_b), ("차 A − B", result)]
    ):
        with column:
            render_matrix(name, matrix)

elif operation == "실수배":
    scalar = st.number_input(
        "실수 k", value=2.0, step=0.5, format="%.2f", key="scalar"
    )
    result = [[scalar * value for value in row] for row in matrix_a]
    st.subheader(f"{format_number(scalar)}A")
    st.markdown(
        '<p class="hint">행렬의 모든 원소에 같은 실수 k를 곱합니다. '
        '왼쪽 숫자를 바꾸면 모든 결과 원소에 즉시 반영됩니다.</p>',
        unsafe_allow_html=True,
    )
    result_columns = st.columns(2)
    for column, (name, matrix) in zip(
        result_columns, [("행렬 A", matrix_a), (f"{format_number(scalar)}A", result)]
    ):
        with column:
            render_matrix(name, matrix)

else:
    result = [
        [
            sum(matrix_a[row][inner] * matrix_b[inner][col] for inner in range(cols_a))
            for col in range(cols_b)
        ]
        for row in range(rows_a)
    ]
    st.subheader("A · B")
    st.markdown(
        '<p class="hint">A의 한 행과 B의 한 열에서 같은 순서의 원소끼리 곱한 뒤, '
        '그 값을 모두 더해 결과 원소 하나를 구합니다.</p>',
        unsafe_allow_html=True,
    )
    result_columns = st.columns(3)
    with result_columns[0]:
        render_matrix("행렬 A · 선택한 행 강조", matrix_a)
    with result_columns[1]:
        render_matrix("행렬 B · 선택한 열 강조", matrix_b)
    with result_columns[2]:
        render_matrix("곱 A · B", result)

    st.markdown("#### 곱셈 과정 살펴보기")
    selector_columns = st.columns(2)
    with selector_columns[0]:
        selected_row = st.selectbox(
            "결과의 행 i 선택",
            range(rows_a),
            format_func=lambda index: f"{index + 1}행",
            key="product_row",
        )
    with selector_columns[1]:
        selected_col = st.selectbox(
            "결과의 열 j 선택",
            range(cols_b),
            format_func=lambda index: f"{index + 1}열",
            key="product_col",
        )

    highlighted_columns = st.columns(3)
    with highlighted_columns[0]:
        render_matrix(
            f"A의 {selected_row + 1}행을 선택",
            matrix_a,
            highlight_row=selected_row,
        )
    with highlighted_columns[1]:
        render_matrix(
            f"B의 {selected_col + 1}열을 선택",
            matrix_b,
            highlight_col=selected_col,
        )
    with highlighted_columns[2]:
        render_matrix(
            "결과에서 계산할 원소",
            result,
            highlight_cell=(selected_row, selected_col),
        )

    terms = []
    products = []
    for inner in range(cols_a):
        left = matrix_a[selected_row][inner]
        right = matrix_b[inner][selected_col]
        terms.append(
            f'<span class="term"><strong>{format_number(left)}</strong> × '
            f'<strong>{format_number(right)}</strong></span>'
        )
        products.append(format_number(left * right))
    expression = " + ".join(terms)
    product_sum = " + ".join(products)
    value = result[selected_row][selected_col]
    st.markdown(
        f'<div class="equation-card">'
        f'<strong>결과 원소 ({selected_row + 1}, {selected_col + 1})</strong><br>'
        f'{expression}<br>'
        f'= {product_sum} = <span class="result-number">{format_number(value)}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.caption("행렬 탐험실 · 값을 직접 바꾸고, 연산의 규칙을 눈으로 확인해 보세요.")
