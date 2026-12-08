
import Data.Char (toLower, isSpace)

-- =========================================
-- SISTEMA EXPERTO DE SEGURIDAD INFORMATICA
-- VERSION FUNCIONAL - HASKELL
-- =========================================

-- Preguntas del sistema
preguntas :: [String]
preguntas =
    [ "Sistema operativo actualizado"
    , "Antivirus instalado y activo"
    , "Firewall habilitado"
    , "Copias de seguridad"
    , "Autenticacion de dos factores"
    ]

-- Recomendaciones
recomendaciones :: [String]
recomendaciones =
    [ "Actualiza tu sistema operativo."
    , "Instala y activa un antivirus."
    , "Activa el firewall de tu equipo."
    , "Realiza copias de seguridad."
    , "Activa la autenticacion de dos factores."
    ]

-- Normalizar texto
normalizar :: String -> String
normalizar = map toLower . limpiar
    where
        limpiar = reverse . dropWhile isSpace
                 . reverse . dropWhile isSpace

-- Contar respuestas negativas
contarRiesgos :: [String] -> Int
contarRiesgos respuestas =
    length (filter (== "no") respuestas)

-- Determinar el nivel de riesgo
nivelRiesgo :: Int -> String
nivelRiesgo riesgos
    | riesgos <= 1 = "BAJO"
    | riesgos <= 3 = "MEDIO"
    | otherwise = "ALTO"

-- Obtener recomendaciones
obtenerRecomendaciones :: [String] -> [String]
obtenerRecomendaciones respuestas =
    [ consejo
    | (respuesta, consejo) <- zip respuestas recomendaciones
    , respuesta == "no"
    ]

-- Evaluar las respuestas
evaluar :: [String] -> String
evaluar respuestas =
    let riesgos = contarRiesgos respuestas
        nivel = nivelRiesgo riesgos
        consejos = obtenerRecomendaciones respuestas

        textoConsejos =
            if null consejos
            then "Excelente. Cumples con las medidas evaluadas."
            else unlines ("RECOMENDACIONES:" : map ("- " ++) consejos)

    in "SISTEMA EXPERTO - HASKELL\n"
       ++ "Nivel de riesgo: " ++ nivel ++ "\n"
       ++ "Respuestas negativas: " ++ show riesgos ++ " de 5\n\n"
       ++ textoConsejos

-- Programa principal
main :: IO ()
main = do
    entrada <- getContents

    let respuestas = map normalizar (lines entrada)

    if length respuestas /= 5
       || any (\r -> r /= "si" && r /= "no") respuestas
    then
        putStrLn "Error: debes proporcionar cinco respuestas validas."
    else
        putStrLn (evaluar respuestas)
