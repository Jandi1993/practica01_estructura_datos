from typing import List, Optional


class RegistroAporte:
    """Representa un aporte mensual encapsulando sus atributos y validaciones."""

    MESES = [
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
    ]

    def __init__(
        self,
        cedula: str,
        nombres: str,
        cargo: str,
        mes_indice: int,
        valor_aporte: float,
        al_dia: bool,
    ) -> None:
        self.cedula = cedula
        self.nombres = nombres
        self.cargo = cargo
        self.mes_indice = mes_indice
        self.valor_aporte = valor_aporte
        self.al_dia = al_dia

    @property
    def cedula(self) -> str:
        return self.__cedula

    @cedula.setter
    def cedula(self, valor: str) -> None:
        limpio = valor.strip()
        if not limpio.isdigit() or len(limpio) != 10:
            raise ValueError("La cédula debe contener exactamente 10 dígitos numéricos.")
        self.__cedula = limpio

    @property
    def nombres(self) -> str:
        return self.__nombres

    @nombres.setter
    def nombres(self, valor: str) -> None:
        limpio = " ".join(valor.strip().split())
        if len(limpio) < 3:
            raise ValueError("Los nombres deben tener al menos 3 caracteres.")
        self.__nombres = limpio

    @property
    def cargo(self) -> str:
        return self.__cargo

    @cargo.setter
    def cargo(self, valor: str) -> None:
        limpio = valor.strip()
        if not limpio:
            raise ValueError("El cargo no puede estar vacío.")
        self.__cargo = limpio

    @property
    def mes_indice(self) -> int:
        return self.__mes_indice

    @mes_indice.setter
    def mes_indice(self, indice: int) -> None:
        if not isinstance(indice, int) or not (0 <= indice < 12):
            raise ValueError("El mes debe estar entre 1 y 12.")
        self.__mes_indice = indice

    @property
    def valor_aporte(self) -> float:
        return self.__valor_aporte

    @valor_aporte.setter
    def valor_aporte(self, monto: float) -> None:
        if monto <= 0:
            raise ValueError("El valor del aporte debe ser mayor que 0.")
        self.__valor_aporte = round(float(monto), 2)

    @property
    def al_dia(self) -> bool:
        return self.__al_dia

    @al_dia.setter
    def al_dia(self, estado: bool) -> None:
        if not isinstance(estado, bool):
            raise ValueError("El estado debe ser booleano (al día o pendiente).")
        self.__al_dia = estado

    @property
    def nombre_mes(self) -> str:
        return self.MESES[self.__mes_indice]

    @property
    def estado_texto(self) -> str:
        return "Al día" if self.__al_dia else "Pendiente"

    def _str_(self) -> str:
        return (
            f"Cédula: {self._cedula} | Nombre: {self._nombres} | "
            f"Cargo: {self.__cargo} | Mes: {self.nombre_mes} | "
            f"Aporte: ${self.__valor_aporte:.2f} | Estado: {self.estado_texto}"
        )


class GestorAsociacion:
    """Gestiona los registros mediante un vector (lista) y una matriz integrante x mes."""

    def __init__(self) -> None:
        self.__registros: List[RegistroAporte] = []
        self.__integrantes: List[str] = []
        self.__matriz_aportes: List[List[float]] = []

    @property
    def total_registros(self) -> int:
        return len(self.__registros)

    def __obtener_o_crear_fila_integrante(self, nombre: str) -> int:
        for idx, integrante in enumerate(self.__integrantes):
            if integrante.lower() == nombre.lower():
                return idx
        self.__integrantes.append(nombre)
        self.__matriz_aportes.append([0.0 for _ in range(12)])
        return len(self.__integrantes) - 1

    def registrar_aporte(self, registro: RegistroAporte) -> None:
        self.__registros.append(registro)
        fila = self.__obtener_o_crear_fila_integrante(registro.nombres)
        columna = registro.mes_indice
        self.__matriz_aportes[fila][columna] = round(
            self.__matriz_aportes[fila][columna] + registro.valor_aporte, 2
        )

    def listar_registros(self) -> List[RegistroAporte]:
        return list(self.__registros)

    def consultar_por_criterio(self, criterio: str, valor_busqueda: str) -> List[RegistroAporte]:
        termino = valor_busqueda.strip().lower()
        resultados: List[RegistroAporte] = []

        for reg in self.__registros:
            if criterio == "1" and reg.cedula.lower() == termino:
                resultados.append(reg)
            elif criterio == "2" and termino in reg.nombres.lower():
                resultados.append(reg)
            elif criterio == "3" and termino in reg.estado_texto.lower():
                resultados.append(reg)
            elif criterio == "4" and termino in reg.nombre_mes.lower():
                resultados.append(reg)

        return resultados

    def obtener_matriz_y_estadisticas(self) -> Optional[dict]:
        if not self.__matriz_aportes:
            return None

        totales_por_integrante: List[float] = []
        promedios_por_integrante: List[float] = []

        for fila in self.__matriz_aportes:
            suma_fila = round(sum(fila), 2)
            meses_activos = sum(1 for monto in fila if monto > 0)
            promedio_fila = round(suma_fila / meses_activos, 2) if meses_activos > 0 else 0.0
            totales_por_integrante.append(suma_fila)
            promedios_por_integrante.append(promedio_fila)

        totales_por_mes: List[float] = []
        for col in range(12):
            suma_col = round(
                sum(self.__matriz_aportes[fila][col] for fila in range(len(self.__matriz_aportes))),
                2,
            )
            totales_por_mes.append(suma_col)
        total_general = round(sum(totales_por_integrante), 2)

        return {
            "integrantes": list(self.__integrantes),
            "matriz": [list(fila) for fila in self.__matriz_aportes],
            "totales_integrante": totales_por_integrante,
            "promedios_integrante": promedios_por_integrante,
            "totales_mes": totales_por_mes,
            "total_general": total_general,
        }
