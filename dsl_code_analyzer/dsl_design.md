# Rancangan DSL untuk Static Code Analyzer

## 1. Tujuan DSL
DSL (Domain Specific Language) digunakan untuk
menuliskan aturan pemeriksaan pada source code
Aplikasi Manajemen Order.

Pemeriksaan difokuskan pada jumlah parameter,
tipe data numerik int dan float, serta tipe return
fungsi.

## 2. Kata Kunci DSL
| Kata Kunci | Fungsi |
|---|---|
| CHECK | Memulai pemeriksaan |
| FUNCTION | Menentukan fungsi yang diperiksa |
| PARAMETERS | Menentukan aturan parameter |
| COUNT | Menentukan jumlah parameter |
| REQUIRE | Menyatakan persyaratan |
| PARAMETER | Menentukan nama parameter |
| TYPE | Menentukan tipe data |
| OPERATOR | Menentukan operator yang harus digunakan fungsi |
| RETURN | Menentukan tipe nilai kembali |
| END | Mengakhiri aturan pemeriksaan |

## 3. Identifier
Identifier digunakan untuk menyatakan nama fungsi
dan nama parameter.

Identifier dapat terdiri dari huruf, angka, dan
underscore (_), tetapi tidak boleh diawali angka.

Contoh identifier valid:
- calculate_tax
- add_item
- tax_rate
- quantity

Contoh identifier tidak valid:
- 123tax
- 1quantity


## 4. Aturan Jumlah Parameter
Jumlah parameter digunakan untuk menentukan banyaknya
parameter fungsi yang harus sesuai dengan aturan DSL.

Parameter self tidak dihitung dalam pemeriksaan.

Contoh:
- calculate_tax memiliki 1 parameter.
- add_item memiliki 2 parameter.


## 5. Aturan Tipe Data
DSL mendukung dua tipe data numerik:

- int: untuk nilai bilangan bulat.
- float: untuk nilai bilangan desimal.

Aturan tipe data digunakan untuk memeriksa
kesesuaian anotasi tipe parameter pada fungsi.

## 6. Aturan Return
Aturan return digunakan untuk menentukan tipe data
yang diharapkan dari nilai kembali suatu fungsi.

Tipe return yang didukung:
- int
- float

## 7. Contoh Sintaks DSL

### Aturan calculate_area

CHECK FUNCTION calculate_area
    PARAMETERS COUNT 2
    REQUIRE OPERATOR *
    REQUIRE RETURN
END

### Aturan add_item

CHECK FUNCTION add_item
    PARAMETERS COUNT 2
    REQUIRE PARAMETER quantity TYPE int
END

### Aturan calculate_tax

CHECK FUNCTION calculate_tax
    PARAMETERS COUNT 1
    REQUIRE PARAMETER tax_rate TYPE float
    REQUIRE RETURN TYPE float
END


## 8. Aturan Grammar dalam Bentuk EBNF

program = function_rule, { function_rule } ;

function_rule = "CHECK", "FUNCTION", identifier,
                requirement, { requirement }, "END" ;

requirement = parameter_count
            | parameter_type
            | operator_rule
            | return_rule
            | return_type ;

parameter_count = "PARAMETERS", "COUNT", integer ;

parameter_type = "REQUIRE", "PARAMETER", identifier,
                 "TYPE", data_type ;

operator_rule = "REQUIRE", "OPERATOR", operator ;

return_rule = "REQUIRE", "RETURN" ;

return_type = "REQUIRE", "RETURN", "TYPE", data_type ;

data_type = "int" | "float" ;

operator = "*" | "+" | "-" | "/" ;

identifier = letter_or_underscore,
             { letter | digit | "_" } ;

integer = digit, { digit } ;

letter_or_underscore = letter | "_" ;

letter = "A" | ... | "Z" | "a" | ... | "z" ;

digit = "0" | "1" | ... | "9" ;
